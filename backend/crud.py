from sqlalchemy.orm import Session
from sqlalchemy import and_
from models import Application, Admin
from schemas import ApplicationCreate, ApplicationUpdate, AdminCreate
from auth import send_appointment_email
from datetime import datetime

# Application CRUD operations
def create_application(db, application: ApplicationCreate):
    """Create a new application"""
    db_application = Application(**application.dict())
    db.add(db_application)
    db.commit()
    db.refresh(db_application)
    return db_application

def get_applications(db, skip: int = 0, limit: int = 100, status: str = None):
    """Get all applications with optional status filter"""
    query = db.query(Application)
    if status:
        query = query.filter(Application.status == status)
    return query.offset(skip).limit(limit).all()

def get_application_by_id(db, application_id: int):
    """Get application by ID"""
    return db.query(Application).filter(Application.id == application_id).first()

def update_application(db, application_id: int, application_update: ApplicationUpdate, admin_id: int):
    """Update an application"""
    db_application = db.query(Application).filter(Application.id == application_id).first()
    if db_application:
        update_data = application_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_application, field, value)

        if update_data:  # Only update if there are changes
            db_application.reviewed_at = datetime.utcnow()
            db_application.reviewed_by = admin_id

        db.commit()
        db.refresh(db_application)

        # Send email if approved with appointment details
        if (db_application.status == 'approved' and
            db_application.appointment_date and
            db_application.appointment_time):
            send_appointment_email(
                db_application.email,
                db_application.full_name,
                db_application.appointment_date,
                db_application.appointment_time
            )

    return db_application

def delete_application(db, application_id: int):
    """Delete an application"""
    db_application = db.query(Application).filter(Application.id == application_id).first()
    if db_application:
        db.delete(db_application)
        db.commit()
    return db_application

# Admin CRUD operations
def create_admin(db, admin: AdminCreate):
    """Create a new admin"""
    hashed_password = get_password_hash(admin.password)
    db_admin = Admin(
        username=admin.username,
        email=admin.email,
        full_name=admin.full_name,
        hashed_password=hashed_password
    )
    db.add(db_admin)
    db.commit()
    db.refresh(db_admin)
    return db_admin

def get_admin_by_username(db, username: str):
    """Get admin by username"""
    return db.query(Admin).filter(Admin.username == username).first()

def get_admins(db, skip: int = 0, limit: int = 100):
    """Get all admins"""
    return db.query(Admin).offset(skip).limit(limit).all()

def update_admin(db, admin_id: int, update_data: dict):
    """Update an admin's profile and/or password"""
    db_admin = db.query(Admin).filter(Admin.id == admin_id).first()
    if not db_admin:
        return None

    # Only update fields that are provided
    for field, value in update_data.items():
        if value is None:
            continue
        setattr(db_admin, field, value)

    db.commit()
    db.refresh(db_admin)
    return db_admin

# Statistics
def get_application_stats(db):
    """Get application statistics"""
    total = db.query(Application).count()
    pending = db.query(Application).filter(Application.status == "pending").count()
    approved = db.query(Application).filter(Application.status == "approved").count()
    rejected = db.query(Application).filter(Application.status == "rejected").count()

    return {
        "total": total,
        "pending": pending,
        "approved": approved,
        "rejected": rejected
    }