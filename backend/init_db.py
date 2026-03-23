#!/usr/bin/env python3
"""
Database initialization script for Malawi Immigration Services
Creates the database and initial admin user
"""

from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
from crud import create_admin
from schemas import AdminCreate
from auth import get_password_hash

def init_database():
    """Initialize database and create tables"""
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")

def create_initial_admin():
    """Create initial admin user"""
    db = SessionLocal()
    try:
        # Check if admin already exists
        from crud import get_admin_by_username
        existing_admin = get_admin_by_username(db, "admin")
        if existing_admin:
            print("Initial admin user already exists!")
            return

        # Create initial admin
        admin_data = AdminCreate(
            username="admin",
            email="admin@immigration.gov.mw",
            full_name="System Administrator",
            password="admin123"  # Change this in production!
        )

        admin = create_admin(db=db, admin=admin_data)
        print(f"Initial admin user created successfully!")
        print(f"Username: {admin.username}")
        print(f"Email: {admin.email}")
        print("Password: admin123 (CHANGE THIS IMMEDIATELY!)")

    except Exception as e:
        print(f"Error creating initial admin: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    init_database()
    create_initial_admin()
    create_initial_admin()
    print("\nDatabase initialization completed!")
    print("You can now run the server with: python main.py")