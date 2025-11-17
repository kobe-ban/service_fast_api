"""
Pydantic Schemas สำหรับ API Responses
"""
from pydantic import BaseModel, Field
from typing import Any, Dict, List, Optional
from datetime import datetime


class ApiResponse(BaseModel):
    """Base response schema สำหรับ API ทั้งหมด"""
    success: bool = Field(description="สถานะความสำเร็จ")
    message: str = Field(description="ข้อความตอบกลับ")
    timestamp: datetime = Field(default_factory=datetime.now, description="เวลาที่ตอบกลับ")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class MetaData(BaseModel):
    """Metadata สำหรับ response"""
    count: int = Field(default=0, description="จำนวนข้อมูล")
    version: str = Field(default="1.0.0", description="เวอร์ชัน API")


class DataResponse(ApiResponse):
    """Response schema สำหรับข้อมูล"""
    data: Dict[str, Any] = Field(default_factory=dict, description="ข้อมูล")
    meta: MetaData = Field(default_factory=MetaData, description="Metadata")


class SchemaMetaData(BaseModel):
    """Metadata สำหรับ schema response"""
    tables: int = Field(default=0, description="จำนวนตาราง")
    version: str = Field(default="1.0.0", description="เวอร์ชัน API")


class SchemaResponse(ApiResponse):
    """Response schema สำหรับ database schema"""
    schema_data: Dict[str, List[Dict[str, Any]]] = Field(default_factory=dict, description="Schema ของ database", alias="schema")
    meta: SchemaMetaData = Field(default_factory=SchemaMetaData, description="Metadata")
    
    class Config:
        populate_by_name = True


class ErrorDetail(BaseModel):
    """Error detail schema"""
    code: Optional[str] = Field(default=None, description="Error code")
    detail: Optional[str] = Field(default=None, description="รายละเอียดของ error")


class ErrorResponse(ApiResponse):
    """Response schema สำหรับ error"""
    error: Optional[ErrorDetail] = Field(default=None, description="ข้อมูล error")
    meta: MetaData = Field(default_factory=MetaData, description="Metadata")


class TableInfo(BaseModel):
    """ข้อมูลของตาราง"""
    table_name: str = Field(description="ชื่อตาราง")


class TablesResponse(ApiResponse):
    """Response schema สำหรับรายชื่อตาราง"""
    tables: List[str] = Field(default_factory=list, description="รายชื่อตาราง")
    meta: MetaData = Field(default_factory=MetaData, description="Metadata")


class ColumnSchema(BaseModel):
    """Schema ของ column"""
    column_name: str = Field(description="ชื่อ column")
    data_type: str = Field(description="ประเภทข้อมูล")
    character_maximum_length: Optional[int] = Field(default=None, description="ความยาวสูงสุด")
    is_nullable: str = Field(description="สามารถเป็น NULL ได้หรือไม่")
    column_default: Optional[str] = Field(default=None, description="ค่า default")


class ApiDocumentation(BaseModel):
    """API Documentation schema"""
    version: str = Field(default="1.0.0", description="เวอร์ชัน API")
    title: str = Field(default="FastAPI Database Service", description="ชื่อ API")
    description: str = Field(description="คำอธิบาย API")
    endpoints: List[Dict[str, Any]] = Field(description="รายการ endpoints")
