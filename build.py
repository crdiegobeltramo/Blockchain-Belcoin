#!/usr/bin/env python3
"""
Build script for Belcoin Blockchain

This script automates the build and installation process for the Belcoin project.
It can create source distributions, wheel distributions, and install the package.
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed:")
        print(f"   Error: {e}")
        print(f"   Output: {e.stdout}")
        print(f"   Error: {e.stderr}")
        return None

def clean_build_files():
    """Clean up build artifacts"""
    print("🧹 Cleaning build files...")
    dirs_to_clean = ['build', 'dist', '*.egg-info']
    for dir_pattern in dirs_to_clean:
        for path in Path('.').glob(dir_pattern):
            if path.is_dir():
                shutil.rmtree(path)
                print(f"   Removed {path}")
            elif path.is_file():
                path.unlink()
                print(f"   Removed {path}")

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        sys.exit(1)
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")

def install_dependencies():
    """Install required dependencies"""
    print("📦 Installing dependencies...")
    run_command("pip install --upgrade pip setuptools wheel", "Upgrading pip, setuptools, and wheel")
    run_command("pip install -r requirements.txt", "Installing project dependencies")

def build_package():
    """Build the package"""
    print("🔨 Building package...")
    
    # Clean previous builds
    clean_build_files()
    
    # Build source distribution
    run_command("python setup.py sdist", "Building source distribution")
    
    # Build wheel distribution
    run_command("python setup.py bdist_wheel", "Building wheel distribution")
    
    print("✅ Package built successfully!")

def install_package():
    """Install the package in development mode"""
    print("📥 Installing package in development mode...")
    run_command("pip install -e .", "Installing package")

def create_executable():
    """Create executable using PyInstaller"""
    print("🔧 Creating executable...")
    
    # Install PyInstaller if not available
    run_command("pip install pyinstaller", "Installing PyInstaller")
    
    # Create executable
    run_command("pyinstaller --onefile --name belcoin main.py", "Creating executable")
    
    print("✅ Executable created in dist/ directory!")

def show_help():
    """Show help information"""
    print("""
Belcoin Blockchain Build Script

Usage: python build.py [command]

Commands:
    clean       - Clean build artifacts
    build       - Build source and wheel distributions
    install     - Install package in development mode
    executable  - Create standalone executable
    all         - Run all steps (clean, build, install)
    help        - Show this help message

Examples:
    python build.py build          # Build package distributions
    python build.py install        # Install package
    python build.py executable     # Create executable
    python build.py all            # Run all steps
    """)

def main():
    """Main function"""
    if len(sys.argv) < 2:
        show_help()
        return
    
    command = sys.argv[1].lower()
    
    if command == "help":
        show_help()
    elif command == "clean":
        clean_build_files()
    elif command == "build":
        check_python_version()
        install_dependencies()
        build_package()
    elif command == "install":
        check_python_version()
        install_dependencies()
        install_package()
    elif command == "executable":
        check_python_version()
        install_dependencies()
        create_executable()
    elif command == "all":
        check_python_version()
        install_dependencies()
        clean_build_files()
        build_package()
        install_package()
        create_executable()
    else:
        print(f"❌ Unknown command: {command}")
        show_help()

if __name__ == "__main__":
    main()
