from pydantic import BaseModel, EmailStr, ConfigDict
from typing import Optional
from datetime import datetime

# Application schemas
class ApplicationBase(BaseModel):
    full_name: str
    date_of_birth: str
    country_name: str
    national_id: str
    passport_nature: str
    phone_number: str
    email: EmailStr

class ApplicationCreate(ApplicationBase):
    pass

class ApplicationUpdate(BaseModel):
    status: Optional[str] = None
    appointment_date: Optional[str] = None
    appointment_time: Optional[str] = None
    admin_notes: Optional[str] = None

class ApplicationResponse(ApplicationBase):
    id: int
    status: str
    appointment_date: Optional[str]
    appointment_time: Optional[str]
    admin_notes: Optional[str]
    submitted_at: datetime
    reviewed_at: Optional[datetime]
    reviewed_by: Optional[int]

    model_config = ConfigDict(from_attributes=True)

# Admin schemas
class AdminBase(BaseModel):
    username: str
    email: EmailStr
    full_name: str

class AdminCreate(AdminBase):
    password: str

class AdminResponse(AdminBase):
    id: int
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

class AdminUpdate(BaseModel):
    full_name: Optional[str] = None
    email: Optional[EmailStr] = None
    current_password: Optional[str] = None
    new_password: Optional[str] = None

# Authentication schemas
class LoginRequest(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None