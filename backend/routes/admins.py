from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Any
from database import get_db
from schemas import AdminCreate, AdminResponse, AdminUpdate
from crud import create_admin, get_admins, get_admin_by_username, update_admin
from auth import get_current_admin, verify_password, get_password_hash


router = APIRouter()

@router.post("/", response_model=AdminResponse)
def create_new_admin(
    admin: AdminCreate,
    db = Depends(get_db),
    current_admin: dict = Depends(get_current_admin)
):
    """Create a new admin user (admin only)"""
    # Check if username already exists
    db_admin = get_admin_by_username(db, username=admin.username)
    if db_admin:
        raise HTTPException(status_code=400, detail="Username already registered")

    try:
        return create_admin(db=db, admin=admin)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error creating admin: {str(e)}")

@router.get("/", response_model=List[AdminResponse])
def read_admins(
    skip: int = 0,
    limit: int = 100,
    db = Depends(get_db),
    current_admin: dict = Depends(get_current_admin)
):
    """Get all admin users (admin only)"""
    admins = get_admins(db, skip=skip, limit=limit)
    return admins

@router.get("/me", response_model=AdminResponse)
def read_current_admin(
    db = Depends(get_db),
    current_admin: dict = Depends(get_current_admin)
):
    """Get current logged-in admin"""
    return current_admin

@router.put("/me", response_model=AdminResponse)
def update_current_admin(
    admin_update: AdminUpdate,
    db = Depends(get_db),
    current_admin: dict = Depends(get_current_admin)
):
    """Update current admin profile or password"""

    update_data = {}

    if admin_update.full_name is not None:
        update_data['full_name'] = admin_update.full_name

    if admin_update.email is not None:
        update_data['email'] = admin_update.email

    if admin_update.new_password:
        if not admin_update.current_password:
            raise HTTPException(status_code=400, detail="Current password is required to change password")

        if not verify_password(admin_update.current_password, current_admin.hashed_password):
            raise HTTPException(status_code=401, detail="Current password is incorrect")

        update_data['hashed_password'] = get_password_hash(admin_update.new_password)

    if not update_data:
        raise HTTPException(status_code=400, detail="No changes provided")

    updated_admin = update_admin(db, current_admin.id, update_data)
    if not updated_admin:
        raise HTTPException(status_code=404, detail="Admin not found")

    return updated_admin