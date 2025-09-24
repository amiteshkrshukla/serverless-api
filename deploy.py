#!/usr/bin/env python3
"""
Deployment script for the AWS Lambda Time Service
This script helps package and deploy your Lambda function
"""

import os
import shutil
import subprocess
import zipfile
from pathlib import Path

def install_dependencies():
    """Install dependencies to a local directory"""
    print("Installing dependencies...")
    
    # Create a temporary directory for dependencies
    if os.path.exists('package'):
        shutil.rmtree('package')
    os.makedirs('package')
    
    # Install dependencies to the package directory
    # Handle Windows pip differently
    try:
        subprocess.run([
            'pip', 'install', 
            '-r', 'requirements.txt', 
            '-t', 'package'
        ], check=True)
    except subprocess.CalledProcessError:
        # Try alternative approach for Windows
        subprocess.run([
            'python', '-m', 'pip', 'install', 
            '-r', 'requirements.txt', 
            '-t', 'package'
        ], check=True)
    
    print("✓ Dependencies installed")

def create_deployment_package():
    """Create a deployment package (ZIP file) for Lambda"""
    print("Creating deployment package...")
    
    # Copy the Lambda function to the package directory
    shutil.copy('lambda_function.py', 'package/')
    
    # Create ZIP file
    with zipfile.ZipFile('lambda_deployment_package.zip', 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk('package'):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, 'package')
                zipf.write(file_path, arcname)
    
    print("✓ Deployment package created: lambda_deployment_package.zip")
    
    # Clean up package directory
    shutil.rmtree('package')

def main():
    """Main deployment process"""
    print("🚀 AWS Lambda Time Service - Deployment Script")
    print("=" * 50)
    
    try:
        # Check if requirements.txt exists
        if not os.path.exists('requirements.txt'):
            print("❌ requirements.txt not found!")
            return
        
        # Check if lambda_function.py exists
        if not os.path.exists('lambda_function.py'):
            print("❌ lambda_function.py not found!")
            return
        
        install_dependencies()
        create_deployment_package()
        
        print("\n🎉 Deployment package ready!")
        print("\nNext steps:")
        print("1. Go to AWS Lambda Console")
        print("2. Create a new function named 'getTimeInIndia'")
        print("3. Upload the 'lambda_deployment_package.zip' file")
        print("4. Set the runtime to Python 3.9+")
        print("5. Create API Gateway integration")
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Error during dependency installation: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

if __name__ == "__main__":
    main()
