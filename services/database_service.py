"""
Database Service
Business logic สำหรับจัดการข้อมูล database
"""
from typing import Dict, List, Any, Optional
from models import DatabaseRepository
from schemas import DataResponse, SchemaResponse, TablesResponse, MetaData, SchemaMetaData
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class DatabaseService:
    """Service สำหรับจัดการ business logic ของ database operations"""
    
    @staticmethod
    async def get_all_data() -> DataResponse:
        """ดึงข้อมูลทั้งหมดจากทุกตาราง"""
        try:
            data = await DatabaseRepository.get_all_data()
            count = sum(len(records) for records in data.values())
            
            return DataResponse(
                success=True,
                message="ดึงข้อมูลทั้งหมดสำเร็จ",
                timestamp=datetime.now(),
                data=data,
                meta=MetaData(count=count, version="1.0.0")
            )
        except Exception as e:
            logger.error(f"Error in get_all_data: {e}")
            raise
    
    @staticmethod
    async def get_data_from_table(table_name: str) -> DataResponse:
        """ดึงข้อมูลจากตารางที่ระบุ"""
        try:
            data = await DatabaseRepository.get_all_from_table(table_name)
            
            return DataResponse(
                success=True,
                message=f"ดึงข้อมูลจากตาราง {table_name} สำเร็จ",
                timestamp=datetime.now(),
                data={table_name: data},
                meta=MetaData(count=len(data), version="1.0.0")
            )
        except ValueError as e:
            logger.warning(f"Table not found: {e}")
            raise
        except Exception as e:
            logger.error(f"Error in get_data_from_table: {e}")
            raise
    
    @staticmethod
    async def get_data_by_id(table_name: str, record_id: Any) -> DataResponse:
        """ดึงข้อมูลจากตารางตาม ID"""
        try:
            data = await DatabaseRepository.get_by_id_from_table(table_name, record_id)
            
            if data is None:
                raise ValueError(f"ไม่พบข้อมูล ID: {record_id} ในตาราง {table_name}")
            
            return DataResponse(
                success=True,
                message=f"ดึงข้อมูล ID: {record_id} สำเร็จ",
                timestamp=datetime.now(),
                data={table_name: data},
                meta=MetaData(count=1, version="1.0.0")
            )
        except ValueError as e:
            logger.warning(f"Data not found: {e}")
            raise
        except Exception as e:
            logger.error(f"Error in get_data_by_id: {e}")
            raise
    
    @staticmethod
    async def get_all_tables() -> TablesResponse:
        """ดึงรายชื่อตารางทั้งหมด"""
        try:
            tables_data = await DatabaseRepository.get_all_tables()
            tables = [t['table_name'] for t in tables_data]
            
            return TablesResponse(
                success=True,
                message="ดึงรายชื่อตารางสำเร็จ",
                timestamp=datetime.now(),
                tables=tables,
                meta=MetaData(count=len(tables), version="1.0.0")
            )
        except Exception as e:
            logger.error(f"Error in get_all_tables: {e}")
            raise
    
    @staticmethod
    async def get_database_schema() -> SchemaResponse:
        """ดึง schema ของ database ทั้งหมด"""
        try:
            schema = await DatabaseRepository.get_database_schema()
            
            return SchemaResponse(
                success=True,
                message="ดึง schema สำเร็จ",
                timestamp=datetime.now(),
                schema_data=schema,
                meta=SchemaMetaData(tables=len(schema), version="1.0.0")
            )
        except Exception as e:
            logger.error(f"Error in get_database_schema: {e}")
            raise
    
    @staticmethod
    async def get_table_schema(table_name: str) -> SchemaResponse:
        """ดึง schema ของตารางที่ระบุ"""
        try:
            schema = await DatabaseRepository.get_table_schema(table_name)
            
            if not schema:
                raise ValueError(f"ไม่พบตาราง: {table_name}")
            
            return SchemaResponse(
                success=True,
                message=f"ดึง schema ของตาราง {table_name} สำเร็จ",
                timestamp=datetime.now(),
                schema_data={table_name: schema},
                meta=SchemaMetaData(tables=1, version="1.0.0")
            )
        except ValueError as e:
            logger.warning(f"Table not found: {e}")
            raise
        except Exception as e:
            logger.error(f"Error in get_table_schema: {e}")
            raise
    
    @staticmethod
    async def create_data(table_name: str, data: Dict[str, Any]) -> DataResponse:
        """สร้างข้อมูลใหม่ในตาราง"""
        try:
            result = await DatabaseRepository.create_record(table_name, data)
            
            return DataResponse(
                success=True,
                message=f"สร้างข้อมูลในตาราง {table_name} สำเร็จ",
                timestamp=datetime.now(),
                data={table_name: result},
                meta=MetaData(count=1, version="1.0.0")
            )
        except ValueError as e:
            logger.warning(f"Table not found: {e}")
            raise
        except Exception as e:
            logger.error(f"Error in create_data: {e}")
            raise
    
    @staticmethod
    async def update_data(table_name: str, record_id: Any, data: Dict[str, Any]) -> DataResponse:
        """อัพเดตข้อมูลในตาราง"""
        try:
            result = await DatabaseRepository.update_record(table_name, record_id, data)
            
            if result is None:
                raise ValueError(f"ไม่พบข้อมูล ID: {record_id} ในตาราง {table_name}")
            
            return DataResponse(
                success=True,
                message=f"อัพเดตข้อมูล ID: {record_id} สำเร็จ",
                timestamp=datetime.now(),
                data={table_name: result},
                meta=MetaData(count=1, version="1.0.0")
            )
        except ValueError as e:
            logger.warning(f"Data not found: {e}")
            raise
        except Exception as e:
            logger.error(f"Error in update_data: {e}")
            raise
    
    @staticmethod
    async def delete_data(table_name: str, record_id: Any) -> DataResponse:
        """ลบข้อมูลจากตาราง"""
        try:
            # ตรวจสอบว่ามีข้อมูลอยู่จริงก่อนลบ
            existing = await DatabaseRepository.get_by_id_from_table(table_name, record_id)
            
            if existing is None:
                raise ValueError(f"ไม่พบข้อมูล ID: {record_id} ในตาราง {table_name}")
            
            await DatabaseRepository.delete_record(table_name, record_id)
            
            return DataResponse(
                success=True,
                message=f"ลบข้อมูล ID: {record_id} สำเร็จ",
                timestamp=datetime.now(),
                data={table_name: existing},
                meta=MetaData(count=1, version="1.0.0")
            )
        except ValueError as e:
            logger.warning(f"Data not found: {e}")
            raise
        except Exception as e:
            logger.error(f"Error in delete_data: {e}")
            raise
