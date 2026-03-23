from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext
from decouple import config
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from models import Admin
from database import get_db
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from database import get_db

# Security configuration
SECRET_KEY = config("SECRET_KEY", default="your-secret-key-here")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")

pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")

def send_appointment_email(to_email: str, full_name: str, appointment_date: str, appointment_time: str):
    """Send appointment confirmation email to applicant"""
    try:
        msg = MIMEMultipart()
        msg['From'] = config("FROM_EMAIL", default="admin@immigration.gov.mw")
        msg['To'] = to_email
        msg['Subject'] = "Malawi Immigration Services - Appointment Confirmation"

        body = f"""
Dear {full_name},

Your immigration application has been approved!

Please visit our office for further processing at the following date and time:

Date: {appointment_date}
Time: {appointment_time}

Location: Malawi Immigration Services Office
Address: [Office Address]

Please bring the following documents:
- Original passport
- National ID
- Application confirmation (this email)

If you have any questions, please contact us at:
Phone: +265 123 456 789
Email: info@immigration.gov.mw

Thank you for choosing Malawi Immigration Services.

Best regards,
Malawi Immigration Services Team
        """

        msg.attach(MIMEText(body, 'plain'))

        server = smtplib.SMTP(config("SMTP_SERVER", default="smtp.gmail.com"), int(config("SMTP_PORT", default=587)))
        server.starttls()
        server.login(config("SMTP_USERNAME", default=""), config("SMTP_PASSWORD", default=""))
        text = msg.as_string()
        server.sendmail(msg['From'], to_email, text)
        server.quit()

        print(f"Appointment email sent to {to_email}")
    except Exception as e:
        print(f"Failed to send email: {e}")
        # For local development, you can log the email content instead
        print("Email content:")
        print(body)

def verify_password(plain_password, hashed_password):
    """Verify a password against its hash"""
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    """Hash a password"""
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """Create JWT access token"""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def authenticate_admin(db, username: str, password: str):
    """Authenticate an admin user"""
    admin = db.query(Admin).filter(Admin.username == username).first()
    if not admin:
        return False
    if not verify_password(password, admin.hashed_password):
        return False
    return admin

def get_current_admin(db = Depends(get_db), token: str = Depends(oauth2_scheme)):
    """Get current admin from JWT token"""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    admin = db.query(Admin).filter(Admin.username == username).first()
    if admin is None:
        raise credentials_exception
    return admin