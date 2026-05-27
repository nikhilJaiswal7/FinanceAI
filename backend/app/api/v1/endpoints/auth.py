from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import timedelta
from app.db.database import get_db
from app.core.security import create_access_token, verify_token
from app.schemas.schemas import UserCreate, User, UserLogin, TokenResponse
from app.services.service import UserService
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register", response_model=User, status_code=status.HTTP_201_CREATED)
async def register(user: UserCreate, db: Session = Depends(get_db)):
    """Register new user"""
    
    # Check if email exists
    existing_user = UserService.get_user_by_email(db, user.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Check if username exists
    existing_username = UserService.get_user_by_username(db, user.username)
    if existing_username:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already taken"
        )
    
    # Create user
    db_user = UserService.create_user(db, user)
    
    logger.info(f"New user registered: {db_user.email}")
    
    return db_user

@router.post("/login", response_model=TokenResponse)
async def login(credentials: UserLogin, db: Session = Depends(get_db)):
    """Login user and get access token"""
    
    # Authenticate user
    user = UserService.authenticate_user(db, credentials.email, credentials.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User account is inactive"
        )
    
    # Create access token
    access_token = create_access_token(
        data={"sub": str(user.id), "email": user.email},
        expires_delta=timedelta(minutes=30)
    )
    
    logger.info(f"User logged in: {user.email}")
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": user
    }

@router.get("/me", response_model=User)
async def get_current_user(
    payload: dict = Depends(verify_token),
    db: Session = Depends(get_db)
):
    """Get current user info"""
    
    user_id = int(payload.get("sub"))
    user = UserService.get_user(db, user_id)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found"
        )
    
    return user

@router.post("/refresh-token")
async def refresh_token(payload: dict = Depends(verify_token)):
    """Refresh access token"""
    
    user_id = payload.get("sub")
    email = payload.get("email")
    
    new_token = create_access_token(
        data={"sub": str(user_id), "email": email},
        expires_delta=timedelta(minutes=30)
    )
    
    return {
        "access_token": new_token,
        "token_type": "bearer"
    }

@router.post("/logout")
async def logout(payload: dict = Depends(verify_token)):
    """Logout user (token is handled client-side)"""
    user_id = payload.get("sub")
    logger.info(f"User logged out: {user_id}")
    return {"message": "Successfully logged out"}
