from sqlalchemy import Column, Integer, String, DateTime, Text, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base

class Application(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(255), nullable=False)
    date_of_birth = Column(String(50), nullable=False)
    country_name = Column(String(100), nullable=False)
    national_id = Column(String(50), nullable=False)
    passport_nature = Column(String(50), nullable=False)
    phone_number = Column(String(20), nullable=False)
    email = Column(String(255), nullable=False)
    status = Column(String(20), default="pending")  # pending, approved, rejected
    appointment_date = Column(String(50), nullable=True)
    appointment_time = Column(String(50), nullable=True)
    admin_notes = Column(Text, nullable=True)
    submitted_at = Column(DateTime(timezone=True), server_default=func.now())
    reviewed_at = Column(DateTime(timezone=True), nullable=True)
    reviewed_by = Column(Integer, ForeignKey("admins.id"), nullable=True)

    # Relationship
    reviewer = relationship("Admin", back_populates="reviewed_applications")

class Admin(Base):
    __tablename__ = "admins"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationship
    reviewed_applications = relationship("Application", back_populates="reviewer")