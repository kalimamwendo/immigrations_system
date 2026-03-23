from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional, Any
from database import get_db
from models import Application
from schemas import ApplicationCreate, ApplicationResponse, ApplicationUpdate
from crud import (
    create_application, get_applications, get_application_by_id,
    update_application, delete_application, get_application_stats
)
from auth import get_current_admin

router = APIRouter()

@router.post("/", response_model=ApplicationResponse)
def submit_application(application: ApplicationCreate, db = Depends(get_db)) -> ApplicationResponse:
    """Submit a new immigration application"""
    try:
        return create_application(db=db, application=application)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error creating application: {str(e)}")

@router.get("/", response_model=List[ApplicationResponse])
def read_applications(
    skip: int = 0,
    limit: int = 100,
    status_filter: Optional[str] = None,
    db = Depends(get_db),
    current_admin: dict = Depends(get_current_admin)
) -> List[ApplicationResponse]:
    """Get all applications (admin only)"""
    applications = get_applications(db, skip=skip, limit=limit, status=status_filter)
    return applications

@router.get("/{application_id}", response_model=ApplicationResponse)
def read_application(
    application_id: int,
    db = Depends(get_db),
    current_admin: dict = Depends(get_current_admin)
) -> ApplicationResponse:
    """Get a specific application by ID (admin only)"""
    db_application = get_application_by_id(db, application_id=application_id)
    if db_application is None:
        raise HTTPException(status_code=404, detail="Application not found")
    return db_application

@router.put("/{application_id}", response_model=ApplicationResponse)
def update_application_endpoint(
    application_id: int,
    application_update: ApplicationUpdate,
    db = Depends(get_db),
    current_admin: dict = Depends(get_current_admin)
) -> ApplicationResponse:
    """Update an application (admin only)"""
    db_application = update_application(
        db=db,
        application_id=application_id,
        application_update=application_update,
        admin_id=current_admin.id
    )
    if db_application is None:
        raise HTTPException(status_code=404, detail="Application not found")
    return db_application

@router.delete("/{application_id}")
def delete_application_endpoint(
    application_id: int,
    db = Depends(get_db),
    current_admin: dict = Depends(get_current_admin)
) -> dict:
    """Delete an application (admin only)"""
    db_application = delete_application(db=db, application_id=application_id)
    if db_application is None:
        raise HTTPException(status_code=404, detail="Application not found")
    return {"message": "Application deleted successfully"}

@router.get("/stats/overview")
def get_application_statistics(
    db = Depends(get_db),
    current_admin: dict = Depends(get_current_admin)
) -> dict:
    """Get application statistics (admin only)"""
    return get_application_stats(db)