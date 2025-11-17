"""
FastAPI Database Service
Main application entry point
"""
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import logging
import sys

from config import settings, Database
from routes import router
from schemas import ErrorResponse, ErrorDetail
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager"""
    # Startup
    logger.info("🚀 เริ่มต้น FastAPI Database Service...")
    try:
        await Database.initialize()
        logger.info("✅ เชื่อมต่อ database สำเร็จ")
    except Exception as e:
        logger.error(f"❌ ไม่สามารถเชื่อมต่อ database: {e}")
        raise
    
    yield
    
    # Shutdown
    logger.info("🛑 ปิดระบบ FastAPI Database Service...")
    await Database.close_all()
    logger.info("✅ ปิดการเชื่อมต่อ database เรียบร้อย")


# Create FastAPI application
app = FastAPI(
    title=settings.PROJECT_NAME,
    description=settings.DESCRIPTION,
    version=settings.VERSION,
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # ในการใช้งานจริงควรระบุ origins ที่อนุญาต
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Exception handlers
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Global exception handler"""
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    
    error_response = ErrorResponse(
        success=False,
        message="เกิดข้อผิดพลาดภายในเซิร์ฟเวอร์",
        timestamp=datetime.now(),
        error=ErrorDetail(
            code="INTERNAL_SERVER_ERROR",
            detail=str(exc) if settings.RELOAD else None  # แสดง detail เฉพาะ dev mode
        ),
        meta={"count": 0, "version": settings.VERSION}
    )
    
    return JSONResponse(
        status_code=500,
        content=error_response.model_dump(mode='json')
    )


# Include routers
app.include_router(router)


# Root endpoint
@app.get("/", tags=["Root"])
async def root():
    """Root endpoint"""
    return {
        "message": "ยินดีต้อนรับสู่ FastAPI Database Service",
        "version": settings.VERSION,
        "docs": "/docs",
        "endpoints": {
            "documentation": "/api",
            "data": "/api/data",
            "tables": "/api/tables",
            "schema": "/api/schema"
        }
    }


# Health check endpoint
@app.get("/health", tags=["Health"])
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "version": settings.VERSION,
        "database": "connected"
    }


if __name__ == "__main__":
    import uvicorn
    
    logger.info(f"""
    ╔══════════════════════════════════════════════════════╗
    ║   FastAPI Database Service                          ║
    ║   Version: {settings.VERSION}                             ║
    ╚══════════════════════════════════════════════════════╝
    
    🚀 Server: http://{settings.HOST}:{settings.PORT}
    📚 API Docs: http://{settings.HOST}:{settings.PORT}/docs
    📖 ReDoc: http://{settings.HOST}:{settings.PORT}/redoc
    🗄️  Database: PostgreSQL
    📊 Environment: {'Development' if settings.RELOAD else 'Production'}
    """)
    
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.RELOAD,
        log_level="info"
    )
