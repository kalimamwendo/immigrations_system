@echo off
echo ========================================
echo Malawi Immigration Services - Setup
echo ========================================
echo.

cd backend

echo [1/4] Creating virtual environment...
python -m venv venv
if %errorlevel% neq 0 (
    echo Error: Failed to create virtual environment
    pause
    exit /b 1
)

echo.
echo [2/4] Activating virtual environment...
call venv\Scripts\activate.bat
if %errorlevel% neq 0 (
    echo Error: Failed to activate virtual environment
    pause
    exit /b 1
)

echo.
echo [3/4] Installing dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Error: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo [4/4] Initializing database...
python init_db.py
if %errorlevel% neq 0 (
    echo Error: Failed to initialize database
    echo Please make sure MySQL is running and check your .env configuration
    pause
    exit /b 1
)

echo.
echo ========================================
echo Setup completed successfully!
echo ========================================
echo.
echo Next steps:
echo 1. Make sure MySQL server is running
echo 2. Update database credentials in backend\.env if needed
echo 3. Run the server: python backend\main.py
echo 4. Open admin.html in your browser for admin access
echo.
echo Default admin credentials:
echo Username: admin
echo Password: admin123
echo.
echo IMPORTANT: Change the default password immediately!
echo.
pause