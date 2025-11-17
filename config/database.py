"""
PostgreSQL Database Configuration
"""
import asyncpg
from config.settings import settings
import logging

logger = logging.getLogger(__name__)


class Database:
    """Database connection manager with connection pooling"""
    
    _pool = None
    
    @classmethod
    async def initialize(cls):
        """Initialize database connection pool"""
        try:
            cls._pool = await asyncpg.create_pool(
                host=settings.DB_HOST,
                port=settings.DB_PORT,
                user=settings.DB_USER,
                password=settings.DB_PASSWORD,
                database=settings.DB_NAME,
                min_size=1,
                max_size=20
            )
            logger.info("✅ เชื่อมต่อ PostgreSQL สำเร็จ")
        except Exception as e:
            logger.error(f"❌ เกิดข้อผิดพลาดในการเชื่อมต่อ PostgreSQL: {e}")
            raise
    
    @classmethod
    async def get_pool(cls):
        """Get the connection pool"""
        if cls._pool is None:
            await cls.initialize()
        return cls._pool
    
    @classmethod
    async def close_all(cls):
        """Close all connections in the pool"""
        if cls._pool:
            await cls._pool.close()
            logger.info("🔌 ปิดการเชื่อมต่อ database ทั้งหมด")


async def get_db():
    """
    Dependency function สำหรับ FastAPI
    ใช้เป็น Depends ใน route handlers
    """
    pool = await Database.get_pool()
    async with pool.acquire() as conn:
        yield conn


async def execute_query(query: str, *args, fetch: str = "all"):
    """
    Execute SQL query และ return ผลลัพธ์
    
    Args:
        query: SQL query string
        *args: Query parameters
        fetch: "all", "one", or "none"
    
    Returns:
        Query results หรือ None
    """
    pool = await Database.get_pool()
    async with pool.acquire() as conn:
        try:
            if fetch == "all":
                result = await conn.fetch(query, *args)
                return [dict(row) for row in result]
            elif fetch == "one":
                result = await conn.fetchrow(query, *args)
                return dict(result) if result else None
            else:
                await conn.execute(query, *args)
                return None
        except Exception as e:
            logger.error(f"Query error: {e}")
            raise
