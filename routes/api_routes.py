"""
API Routes สำหรับ Database operations
"""
from fastapi import APIRouter, HTTPException, status, Depends, Body
from services import DatabaseService
from schemas import DataResponse, SchemaResponse, TablesResponse, ErrorResponse, ErrorDetail
from middleware import verify_token
from datetime import datetime
from typing import Dict, Any
import logging

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/api",
    tags=["Database API"],
    dependencies=[Depends(verify_token)]
)


@router.get("/", summary="API Documentation", dependencies=[])
async def get_api_documentation():
    """แสดง API Documentation"""
    return {
        "version": "1.0.0",
        "title": "FastAPI Database Service",
        "description": "API สำหรับดึงข้อมูลจาก PostgreSQL Database",
        "authentication": {
            "type": "Bearer Token",
            "header": "Authorization: Bearer {token}",
            "note": "ทุก endpoint ต้องใช้ Bearer token (ยกเว้น / และ /api/)"
        },
        "endpoints": [
            {
                "path": "/api/data/{table}",
                "method": "GET",
                "description": "ดึงข้อมูลทั้งหมดจากตารางที่ระบุ",
                "authentication": "Required"
            },
            {
                "path": "/api/data/{table}/{id}",
                "method": "GET",
                "description": "ดึงข้อมูลเฉพาะ ID จากตาราง",
                "authentication": "Required"
            },
            {
                "path": "/api/data/{table}",
                "method": "POST",
                "description": "สร้างข้อมูลใหม่ในตาราง",
                "authentication": "Required",
                "body": {
                    "example": {
                        "column1": "value1",
                        "column2": "value2"
                    }
                }
            },
            {
                "path": "/api/data/{table}/{id}",
                "method": "PUT",
                "description": "อัพเดตข้อมูลตาม ID",
                "authentication": "Required",
                "body": {
                    "example": {
                        "column1": "new_value1",
                        "column2": "new_value2"
                    }
                }
            },
            {
                "path": "/api/data/{table}/{id}",
                "method": "DELETE",
                "description": "ลบข้อมูลตาม ID",
                "authentication": "Required"
            },
            {
                "path": "/api/tables",
                "method": "GET",
                "description": "ดึงรายชื่อตารางทั้งหมดใน database",
                "authentication": "Required"
            },
            {
                "path": "/api/schema",
                "method": "GET",
                "description": "ดึง schema ของ database ทั้งหมด",
                "authentication": "Required"
            },
            {
                "path": "/api/schema/{table}",
                "method": "GET",
                "description": "ดึง schema ของตารางที่ระบุ",
                "authentication": "Required"
            }
        ],
        "examples": {
            "curl": {
                "GET": "curl -H \"Authorization: Bearer {token}\" http://localhost:8000/api/data/users",
                "POST": "curl -X POST -H \"Authorization: Bearer {token}\" -H \"Content-Type: application/json\" -d '{\"name\":\"John\"}' http://localhost:8000/api/data/users",
                "PUT": "curl -X PUT -H \"Authorization: Bearer {token}\" -H \"Content-Type: application/json\" -d '{\"name\":\"Jane\"}' http://localhost:8000/api/data/users/1",
                "DELETE": "curl -X DELETE -H \"Authorization: Bearer {token}\" http://localhost:8000/api/data/users/1"
            }
        }
    }


# @router.get(
#     "/data",
#     response_model=DataResponse,
#     summary="ดึงข้อมูลทั้งหมด",
#     description="ดึงข้อมูลทั้งหมดจากทุกตารางใน database"
# )
# async def get_all_data():
#     """ดึงข้อมูลทั้งหมดจากทุกตาราง"""
#     try:
#         return await DatabaseService.get_all_data()
#     except Exception as e:
#         logger.error(f"Error in get_all_data endpoint: {e}")
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#             detail=str(e)
#         )


@router.get(
    "/data/{table}",
    response_model=DataResponse,
    summary="ดึงข้อมูลจากตาราง",
    description="ดึงข้อมูลทั้งหมดจากตารางที่ระบุ",
    dependencies=[]
)
async def get_data_from_table(table: str):
    """ดึงข้อมูลจากตารางที่ระบุ (ต้องใช้ Bearer token)"""
    try:
        return await DatabaseService.get_data_from_table(table)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Error in get_data_from_table endpoint: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.get(
    "/data/{table}/{id}",
    response_model=DataResponse,
    summary="ดึงข้อมูลตาม ID",
    description="ดึงข้อมูลเฉพาะ ID จากตารางที่ระบุ",
    dependencies=[]
)
async def get_data_by_id(table: str, id: str):
    """ดึงข้อมูลจากตารางตาม ID (ต้องใช้ Bearer token)"""
    try:
        return await DatabaseService.get_data_by_id(table, id)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Error in get_data_by_id endpoint: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.post(
    "/data/{table}",
    response_model=DataResponse,
    summary="สร้างข้อมูลใหม่",
    description="เพิ่มข้อมูลใหม่ลงในตาราง",
    status_code=status.HTTP_201_CREATED,
    dependencies=[]
)
async def create_data(
    table: str,
    data: Dict[str, Any] = Body(...)
):
    """สร้างข้อมูลใหม่ในตาราง (ต้องใช้ Bearer token)"""
    try:
        return await DatabaseService.create_data(table, data)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Error in create_data endpoint: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.put(
    "/data/{table}/{id}",
    response_model=DataResponse,
    summary="อัพเดตข้อมูล",
    description="แก้ไขข้อมูลตาม ID",
    dependencies=[]
)
async def update_data(
    table: str,
    id: str,
    data: Dict[str, Any] = Body(...)
):
    """อัพเดตข้อมูลในตารางตาม ID (ต้องใช้ Bearer token)"""
    try:
        return await DatabaseService.update_data(table, id, data)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Error in update_data endpoint: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.delete(
    "/data/{table}/{id}",
    response_model=DataResponse,
    summary="ลบข้อมูล",
    description="ลบข้อมูลตาม ID",
    dependencies=[]
)
async def delete_data(
    table: str,
    id: str
):
    """ลบข้อมูลจากตารางตาม ID (ต้องใช้ Bearer token)"""
    try:
        return await DatabaseService.delete_data(table, id)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Error in delete_data endpoint: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.get(
    "/tables",
    response_model=TablesResponse,
    summary="ดึงรายชื่อตาราง",
    description="ดึงรายชื่อตารางทั้งหมดใน database",
    dependencies=[]
)
async def get_all_tables():
    """ดึงรายชื่อตารางทั้งหมด (ต้องใช้ Bearer token)"""
    try:
        return await DatabaseService.get_all_tables()
    except Exception as e:
        logger.error(f"Error in get_all_tables endpoint: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.get(
    "/schema",
    response_model=SchemaResponse,
    summary="ดึง Database Schema",
    description="ดึง schema ของ database ทั้งหมด",
    dependencies=[]
)
async def get_database_schema():
    """ดึง schema ของ database ทั้งหมด (ต้องใช้ Bearer token)"""
    try:
        return await DatabaseService.get_database_schema()
    except Exception as e:
        logger.error(f"Error in get_database_schema endpoint: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.get(
    "/schema/{table}",
    response_model=SchemaResponse,
    summary="ดึง Table Schema",
    description="ดึง schema ของตารางที่ระบุ",
    dependencies=[]
)
async def get_table_schema(table: str):
    """ดึง schema ของตารางที่ระบุ (ต้องใช้ Bearer token)"""
    try:
        return await DatabaseService.get_table_schema(table)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Error in get_table_schema endpoint: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
