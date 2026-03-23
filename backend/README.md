# Malawi Immigration Services - Backend API

A FastAPI backend for the Malawi Immigration Application System with MySQL database.

## Features

- **Application Management**: Submit and manage immigration applications
- **Admin Authentication**: JWT-based admin login system
- **Application Review**: Admins can approve/reject applications and set appointment times
- **Statistics Dashboard**: View application statistics
- **CORS Support**: Cross-origin requests enabled for frontend integration

## Tech Stack

- **FastAPI**: Modern Python web framework
- **SQLAlchemy**: ORM for database operations
- **MySQL**: Database for data persistence
- **PyMySQL**: MySQL driver for Python
- **JWT**: JSON Web Tokens for authentication
- **Bcrypt**: Password hashing

## Setup Instructions

### 1. Prerequisites

- Python 3.8+
- MySQL Server
- Git

### 2. Clone and Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Database Setup

1. **Create MySQL Database**:
   ```sql
   CREATE DATABASE immigration_db;
   CREATE USER 'immigration_user'@'localhost' IDENTIFIED BY 'your_password';
   GRANT ALL PRIVILEGES ON immigration_db.* TO 'immigration_user'@'localhost';
   FLUSH PRIVILEGES;
   ```

2. **Update Environment Variables**:
   Edit `.env` file:
   ```
   DATABASE_URL=mysql+pymysql://immigration_user:your_password@localhost/immigration_db
   SECRET_KEY=your-super-secret-key-change-this-in-production-123456789
   ```

3. **Initialize Database**:
   ```bash
   python init_db.py
   ```

### 4. Run the Server

```bash
# Development server
python main.py

# Or with uvicorn directly
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at: http://localhost:8000

## API Documentation

Once the server is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## API Endpoints

### Public Endpoints
- `POST /api/applications/` - Submit new application

### Admin Endpoints (Require Authentication)
- `POST /api/auth/login` - Admin login
- `GET /api/auth/me` - Get current admin info
- `GET /api/applications/` - List all applications
- `GET /api/applications/{id}` - Get specific application
- `PUT /api/applications/{id}` - Update application
- `DELETE /api/applications/{id}` - Delete application
- `GET /api/applications/stats/overview` - Get statistics

## Admin Access

### Default Admin Credentials
- **Username**: admin
- **Password**: admin123
- **Email**: admin@immigration.gov.mw

⚠️ **Important**: Change the default password immediately after first login!

### Admin Dashboard
Access the admin dashboard at: `admin.html`

## Database Schema

### Applications Table
- id (Primary Key)
- full_name, date_of_birth, country_name
- national_id, passport_nature
- phone_number, email
- status (pending/approved/rejected)
- appointment_date, appointment_time
- admin_notes
- submitted_at, reviewed_at, reviewed_by

### Admins Table
- id (Primary Key)
- username, email, hashed_password
- full_name, is_active
- created_at

## Security Features

- JWT token authentication
- Password hashing with bcrypt
- CORS protection
- Input validation
- SQL injection prevention

## Development

### Adding New Features

1. **New Models**: Add to `models.py`
2. **New Schemas**: Add to `schemas.py`
3. **CRUD Operations**: Add to `crud.py`
4. **API Routes**: Add to appropriate route file in `routes/`
5. **Include Router**: Add to `main.py`

### Running Tests

```bash
# Install test dependencies
pip install pytest httpx

# Run tests
pytest
```

## Deployment

### Production Setup

1. **Environment Variables**:
   - Set strong `SECRET_KEY`
   - Use production database URL
   - Configure proper CORS origins

2. **Database Migration**:
   ```bash
   # For production database updates
   python init_db.py
   ```

3. **Run with Gunicorn**:
   ```bash
   pip install gunicorn
   gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
   ```

## Troubleshooting

### Common Issues

1. **Database Connection Error**:
   - Check MySQL server is running
   - Verify database credentials in `.env`
   - Ensure database and user exist

2. **Import Errors**:
   - Activate virtual environment
   - Install all requirements: `pip install -r requirements.txt`

3. **CORS Issues**:
   - Check frontend is running on allowed origin
   - Update CORS settings in `main.py` if needed

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License.