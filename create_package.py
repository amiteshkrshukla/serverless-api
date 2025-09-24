#!/usr/bin/env python3
"""
Simple package creation script for Windows compatibility
"""

import os
import shutil
import zipfile
import subprocess
import sys

def create_package():
    """Create a deployment package manually"""
    print("📦 Creating Lambda deployment package...")
    
    # Create package directory
    if os.path.exists('package'):
        shutil.rmtree('package')
    os.makedirs('package')
    
    # Copy the Lambda function
    shutil.copy('lambda_function.py', 'package/')
    print("✓ Copied lambda_function.py")
    
    # Try to install pytz using pip
    try:
        print("📥 Installing pytz dependency...")
        result = subprocess.run([
            sys.executable, '-m', 'pip', 'install', 'pytz', '-t', 'package'
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✓ pytz installed successfully")
        else:
            print("⚠️  pytz installation failed, but continuing...")
            print("   Note: You may need to install pytz manually in AWS Lambda")
    except Exception as e:
        print(f"⚠️  Dependency installation failed: {e}")
        print("   Note: You may need to install pytz manually in AWS Lambda")
    
    # Create ZIP file
    print("📦 Creating ZIP package...")
    with zipfile.ZipFile('lambda_deployment_package.zip', 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk('package'):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, 'package')
                zipf.write(file_path, arcname)
                print(f"   Added: {arcname}")
    
    print("✓ Deployment package created: lambda_deployment_package.zip")
    
    # Clean up package directory
    shutil.rmtree('package')
    
    # Show package contents
    print("\n📋 Package contents:")
    with zipfile.ZipFile('lambda_deployment_package.zip', 'r') as zipf:
        for file_info in zipf.filelist:
            print(f"   {file_info.filename}")
    
    print(f"\n📏 Package size: {os.path.getsize('lambda_deployment_package.zip') / 1024:.1f} KB")

if __name__ == "__main__":
    create_package()
