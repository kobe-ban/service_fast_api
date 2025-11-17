"""
Database Repository
จัดการ queries และ operations กับ database
"""
from typing import List, Dict, Any, Optional
from config.database import execute_query
import logging

logger = logging.getLogger(__name__)


class DatabaseRepository:
    """Repository สำหรับจัดการ database operations"""
    
    @staticmethod
    async def get_all_tables() -> List[Dict[str, Any]]:
        """ดึงรายชื่อตารางทั้งหมดใน database"""
        query = """
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public' 
            AND table_type = 'BASE TABLE'
            ORDER BY table_name;
        """
        result = await execute_query(query, fetch="all")
        return result if result else []
    
    @staticmethod
    async def get_all_from_table(table_name: str) -> List[Dict[str, Any]]:
        """ดึงข้อมูลทั้งหมดจากตาราง"""
        # ตรวจสอบว่าตารางมีอยู่จริง
        tables = await DatabaseRepository.get_all_tables()
        if not any(t['table_name'] == table_name for t in tables):
            raise ValueError(f"ไม่พบตาราง: {table_name}")
        
        query = f"SELECT * FROM {table_name}"
        result = await execute_query(query, fetch="all")
        return result if result else []
    
    @staticmethod
    async def get_by_id_from_table(table_name: str, record_id: Any) -> Optional[Dict[str, Any]]:
        """ดึงข้อมูลจากตารางตาม ID"""
        # ตรวจสอบว่าตารางมีอยู่จริง
        tables = await DatabaseRepository.get_all_tables()
        if not any(t['table_name'] == table_name for t in tables):
            raise ValueError(f"ไม่พบตาราง: {table_name}")
        
        # หา primary key
        pk_query = """
            SELECT column_name 
            FROM information_schema.key_column_usage 
            WHERE table_name = $1 
            AND constraint_name LIKE '%_pkey'
            LIMIT 1;
        """
        pk_result = await execute_query(pk_query, table_name, fetch="one")
        
        if not pk_result:
            raise ValueError(f"ไม่พบ primary key ในตาราง: {table_name}")
        
        primary_key = pk_result['column_name']
        query = f"SELECT * FROM {table_name} WHERE {primary_key} = $1"
        result = await execute_query(query, record_id, fetch="one")
        
        return result
    
    @staticmethod
    async def get_table_schema(table_name: str) -> List[Dict[str, Any]]:
        """ดึง schema ของตารางที่ระบุ"""
        query = """
            SELECT 
                column_name,
                data_type,
                character_maximum_length,
                is_nullable,
                column_default
            FROM information_schema.columns
            WHERE table_name = $1
            AND table_schema = 'public'
            ORDER BY ordinal_position;
        """
        result = await execute_query(query, table_name, fetch="all")
        return result if result else []
    
    @staticmethod
    async def get_database_schema() -> Dict[str, List[Dict[str, Any]]]:
        """ดึง schema ของ database ทั้งหมด"""
        tables = await DatabaseRepository.get_all_tables()
        schema = {}
        
        for table in tables:
            table_name = table['table_name']
            schema[table_name] = await DatabaseRepository.get_table_schema(table_name)
        
        return schema
    
    @staticmethod
    async def get_all_data() -> Dict[str, List[Dict[str, Any]]]:
        """ดึงข้อมูลทั้งหมดจากทุกตาราง"""
        tables = await DatabaseRepository.get_all_tables()
        all_data = {}
        
        for table in tables:
            table_name = table['table_name']
            try:
                all_data[table_name] = await DatabaseRepository.get_all_from_table(table_name)
            except Exception as e:
                logger.error(f"Error fetching data from {table_name}: {e}")
                all_data[table_name] = []
        
        return all_data
    
    @staticmethod
    async def get_table_count(table_name: str) -> int:
        """นับจำนวนแถวในตาราง"""
        query = f"SELECT COUNT(*) as count FROM {table_name}"
        result = await execute_query(query, fetch="one")
        return result['count'] if result else 0
    
    @staticmethod
    async def create_record(table_name: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """สร้างข้อมูลใหม่ในตาราง"""
        # ตรวจสอบว่าตารางมีอยู่จริง
        tables = await DatabaseRepository.get_all_tables()
        if not any(t['table_name'] == table_name for t in tables):
            raise ValueError(f"ไม่พบตาราง: {table_name}")
        
        # สร้าง SQL INSERT statement
        columns = list(data.keys())
        placeholders = [f"${i+1}" for i in range(len(columns))]
        values = list(data.values())
        
        query = f"""
            INSERT INTO {table_name} ({', '.join(columns)})
            VALUES ({', '.join(placeholders)})
            RETURNING *
        """
        
        result = await execute_query(query, *values, fetch="one")
        return result
    
    @staticmethod
    async def update_record(table_name: str, record_id: Any, data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """อัพเดตข้อมูลในตาราง"""
        # ตรวจสอบว่าตารางมีอยู่จริง
        tables = await DatabaseRepository.get_all_tables()
        if not any(t['table_name'] == table_name for t in tables):
            raise ValueError(f"ไม่พบตาราง: {table_name}")
        
        # หา primary key
        pk_query = """
            SELECT column_name 
            FROM information_schema.key_column_usage 
            WHERE table_name = $1 
            AND constraint_name LIKE '%_pkey'
            LIMIT 1;
        """
        pk_result = await execute_query(pk_query, table_name, fetch="one")
        
        if not pk_result:
            raise ValueError(f"ไม่พบ primary key ในตาราง: {table_name}")
        
        primary_key = pk_result['column_name']
        
        # สร้าง SQL UPDATE statement
        set_clauses = [f"{col} = ${i+1}" for i, col in enumerate(data.keys())]
        values = list(data.values())
        values.append(record_id)
        
        query = f"""
            UPDATE {table_name}
            SET {', '.join(set_clauses)}
            WHERE {primary_key} = ${len(values)}
            RETURNING *
        """
        
        result = await execute_query(query, *values, fetch="one")
        return result
    
    @staticmethod
    async def delete_record(table_name: str, record_id: Any) -> bool:
        """ลบข้อมูลจากตาราง"""
        # ตรวจสอบว่าตารางมีอยู่จริง
        tables = await DatabaseRepository.get_all_tables()
        if not any(t['table_name'] == table_name for t in tables):
            raise ValueError(f"ไม่พบตาราง: {table_name}")
        
        # หา primary key
        pk_query = """
            SELECT column_name 
            FROM information_schema.key_column_usage 
            WHERE table_name = $1 
            AND constraint_name LIKE '%_pkey'
            LIMIT 1;
        """
        pk_result = await execute_query(pk_query, table_name, fetch="one")
        
        if not pk_result:
            raise ValueError(f"ไม่พบ primary key ในตาราง: {table_name}")
        
        primary_key = pk_result['column_name']
        
        # ลบข้อมูล
        query = f"DELETE FROM {table_name} WHERE {primary_key} = $1"
        await execute_query(query, record_id, fetch="none")
        return True
