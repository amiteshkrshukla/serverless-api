@echo off
echo 🚀 AWS Lambda Time Service - Deployment Script
echo ================================================
echo.

echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)

echo ✅ Python found
echo.

echo Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ❌ Failed to install dependencies
    pause
    exit /b 1
)

echo ✅ Dependencies installed
echo.

echo Creating deployment package...
python deploy.py
if errorlevel 1 (
    echo ❌ Deployment package creation failed
    pause
    exit /b 1
)

echo.
echo 🎉 Deployment package ready!
echo.
echo Next steps:
echo 1. Go to AWS Lambda Console
echo 2. Create a new function named 'getTimeInIndia'
echo 3. Upload the 'lambda_deployment_package.zip' file
echo 4. Set the runtime to Python 3.9+
echo 5. Create API Gateway integration
echo.
echo See README.md for detailed instructions
echo.
pause
