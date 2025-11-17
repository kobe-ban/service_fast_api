"""
Authentication middleware and dependencies
"""
from fastapi import Header, HTTPException, status
from config.settings import settings
from typing import Optional
import logging

logger = logging.getLogger(__name__)


async def verify_token(authorization: Optional[str] = Header(None)):
    """
    ตรวจสอบ Bearer token ใน Authorization header
    
    Args:
        authorization: Authorization header value
        
    Raises:
        HTTPException: ถ้า token ไม่ถูกต้อง
        
    Returns:
        str: Token value ถ้าถูกต้อง
    """
    if authorization is None:
        logger.warning("Missing authorization header")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing authorization header",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # ตรวจสอบรูปแบบ Bearer token
    parts = authorization.split()
    if len(parts) != 2 or parts[0].lower() != "bearer":
        logger.warning(f"Invalid authorization header format: {authorization}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    token = parts[1]
    
    # ตรวจสอบ token กับค่าใน settings
    if token != settings.API_TOKEN:
        logger.warning(f"Invalid token attempt: {token[:10]}...")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    logger.info("Token verified successfully")
    return token


async def verify_api_key(x_api_key: Optional[str] = Header(None)):
    """
    ตรวจสอบ API Key ใน X-API-Key header (ทางเลือก)
    
    Args:
        x_api_key: X-API-Key header value
        
    Raises:
        HTTPException: ถ้า API key ไม่ถูกต้อง
        
    Returns:
        str: API key value ถ้าถูกต้อง
    """
    if x_api_key is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing API key"
        )
    
    if x_api_key != settings.API_TOKEN:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key"
        )
    
    return x_api_key
