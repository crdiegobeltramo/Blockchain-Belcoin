#!/usr/bin/env python3
"""
Advanced Installer for Belcoin Blockchain

This script provides multiple installation options:
1. Install as a Python package
2. Create a standalone executable
3. Create a Windows installer
4. Create a portable version
"""

import os
import sys
import subprocess
import shutil
import platform
from pathlib import Path

class BelcoinInstaller:
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.dist_dir = self.project_root / "dist"
        self.build_dir = self.project_root / "build"
        
    def print_banner(self):
        """Print installation banner"""
        print("=" * 60)
        print("           BELCOIN BLOCKCHAIN INSTALLER")
        print("=" * 60)
        print(f"Platform: {platform.system()} {platform.release()}")
        print(f"Python: {sys.version}")
        print(f"Project: {self.project_root}")
        print("=" * 60)
        print()
    
    def check_requirements(self):
        """Check if all requirements are met"""
        print("🔍 Checking requirements...")
        
        # Check Python version
        if sys.version_info < (3, 8):
            print("❌ Python 3.8 or higher is required")
            return False
        
        # Check if we're in the right directory
        if not (self.project_root / "main.py").exists():
            print("❌ main.py not found. Please run this script from the project root.")
            return False
        
        print("✅ Requirements check passed")
        return True
    
    def install_dependencies(self):
        """Install required dependencies"""
        print("📦 Installing dependencies...")
        
        try:
            # Upgrade pip and setuptools
            subprocess.run([sys.executable, "-m", "pip", "install", "--upgrade", "pip", "setuptools", "wheel"], 
                         check=True, capture_output=True)
            
            # Install project dependencies
            if (self.project_root / "requirements.txt").exists():
                subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], 
                             check=True, capture_output=True)
            
            print("✅ Dependencies installed successfully")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to install dependencies: {e}")
            return False
    
    def install_package(self):
        """Install the package in development mode"""
        print("📥 Installing Belcoin package...")
        
        try:
            subprocess.run([sys.executable, "setup.py", "develop"], check=True, capture_output=True)
            print("✅ Package installed successfully")
            print("   You can now run: belcoin, belcoin-node, belcoin-demo")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to install package: {e}")
            return False
    
    def create_executable(self):
        """Create standalone executable using PyInstaller"""
        print("🔧 Creating standalone executable...")
        
        try:
            # Install PyInstaller if not available
            subprocess.run([sys.executable, "-m", "pip", "install", "pyinstaller"], 
                         check=True, capture_output=True)
            
            # Create executable
            cmd = [
                sys.executable, "-m", "PyInstaller",
                "--onefile",
                "--name", "belcoin",
                "--distpath", str(self.dist_dir),
                "--workpath", str(self.build_dir),
                "--specpath", str(self.build_dir),
                "main.py"
            ]
            
            subprocess.run(cmd, check=True)
            
            print("✅ Executable created successfully!")
            print(f"   Location: {self.dist_dir / 'belcoin'}")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to create executable: {e}")
            return False
    
    def create_windows_installer(self):
        """Create Windows installer using NSIS (if available)"""
        if platform.system() != "Windows":
            print("⚠️  Windows installer creation is only available on Windows")
            return False
        
        print("🔧 Creating Windows installer...")
        
        # Check if NSIS is available
        nsis_path = shutil.which("makensis")
        if not nsis_path:
            print("❌ NSIS not found. Please install NSIS to create Windows installers.")
            print("   Download from: https://nsis.sourceforge.io/Download")
            return False
        
        # Create NSIS script
        nsis_script = self.create_nsis_script()
        
        try:
            subprocess.run([nsis_path, nsis_script], check=True)
            print("✅ Windows installer created successfully!")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to create Windows installer: {e}")
            return False
    
    def create_nsis_script(self):
        """Create NSIS script for Windows installer"""
        nsis_content = f"""
!define PRODUCT_NAME "Belcoin Blockchain"
!define PRODUCT_VERSION "1.0.0"
!define PRODUCT_PUBLISHER "Belcoin Team"
!define PRODUCT_WEB_SITE "https://github.com/yourusername/belcoin-blockchain"
!define PRODUCT_DIR_REGKEY "Software\\Microsoft\\Windows\\CurrentVersion\\App Paths\\belcoin.exe"
!define PRODUCT_UNINST_KEY "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${{PRODUCT_NAME}}"
!define PRODUCT_UNINST_ROOT_KEY "HKLM"

SetCompressor lzma

Name "${{PRODUCT_NAME}} ${{PRODUCT_VERSION}}"
OutFile "{self.dist_dir}\\BelcoinSetup.exe"
InstallDir "$PROGRAMFILES\\Belcoin"
InstallDirRegKey HKLM "${{PRODUCT_DIR_REGKEY}}" ""
ShowInstDetails show
ShowUnInstDetails show

Section "MainSection" SEC01
  SetOutPath "$INSTDIR"
  SetOverwrite ifnewer
  File "{self.dist_dir}\\belcoin.exe"
  File "README.md"
  File "requirements.txt"
  
  CreateDirectory "$SMPROGRAMS\\Belcoin"
  CreateShortCut "$SMPROGRAMS\\Belcoin\\Belcoin.lnk" "$INSTDIR\\belcoin.exe"
  CreateShortCut "$DESKTOP\\Belcoin.lnk" "$INSTDIR\\belcoin.exe"
  
  WriteUninstaller "$INSTDIR\\uninst.exe"
  WriteRegStr HKLM "${{PRODUCT_DIR_REGKEY}}" "" "$INSTDIR\\belcoin.exe"
SectionEnd

Section Uninstall
  Delete "$INSTDIR\\uninst.exe"
  Delete "$INSTDIR\\belcoin.exe"
  Delete "$INSTDIR\\README.md"
  Delete "$INSTDIR\\requirements.txt"
  
  Delete "$SMPROGRAMS\\Belcoin\\Belcoin.lnk"
  Delete "$DESKTOP\\Belcoin.lnk"
  
  RMDir "$SMPROGRAMS\\Belcoin"
  RMDir "$INSTDIR"
  
  DeleteRegKey HKLM "${{PRODUCT_UNINST_KEY}}"
  DeleteRegKey HKLM "${{PRODUCT_DIR_REGKEY}}"
SectionEnd
"""
        
        nsis_script_path = self.build_dir / "installer.nsi"
        nsis_script_path.parent.mkdir(exist_ok=True)
        
        with open(nsis_script_path, 'w') as f:
            f.write(nsis_content)
        
        return str(nsis_script_path)
    
    def create_portable_version(self):
        """Create a portable version with all dependencies"""
        print("📦 Creating portable version...")
        
        try:
            # Create portable directory
            portable_dir = self.dist_dir / "Belcoin-Portable"
            portable_dir.mkdir(exist_ok=True)
            
            # Copy main executable
            if (self.dist_dir / "belcoin").exists():
                shutil.copy2(self.dist_dir / "belcoin", portable_dir / "belcoin.exe")
            
            # Copy Python files
            for py_file in self.project_root.glob("*.py"):
                shutil.copy2(py_file, portable_dir)
            
            # Copy other important files
            for file_name in ["README.md", "requirements.txt", "config.py"]:
                if (self.project_root / file_name).exists():
                    shutil.copy2(self.project_root / file_name, portable_dir)
            
            # Create run script
            if platform.system() == "Windows":
                run_script = portable_dir / "run.bat"
                with open(run_script, 'w') as f:
                    f.write("@echo off\nbelcoin.exe\npause\n")
            else:
                run_script = portable_dir / "run.sh"
                with open(run_script, 'w') as f:
                    f.write("#!/bin/bash\n./belcoin\n")
                os.chmod(run_script, 0o755)
            
            print("✅ Portable version created successfully!")
            print(f"   Location: {portable_dir}")
            return True
            
        except Exception as e:
            print(f"❌ Failed to create portable version: {e}")
            return False
    
    def show_menu(self):
        """Show installation menu"""
        print("Choose installation option:")
        print("1. Install as Python package (recommended for developers)")
        print("2. Create standalone executable")
        print("3. Create Windows installer (Windows only)")
        print("4. Create portable version")
        print("5. Install everything")
        print("6. Exit")
        print()
        
        while True:
            try:
                choice = input("Enter your choice (1-6): ").strip()
                if choice in ['1', '2', '3', '4', '5', '6']:
                    return choice
                else:
                    print("Please enter a number between 1 and 6")
            except KeyboardInterrupt:
                print("\nInstallation cancelled")
                return '6'
    
    def run(self):
        """Run the installer"""
        self.print_banner()
        
        if not self.check_requirements():
            return False
        
        if not self.install_dependencies():
            return False
        
        choice = self.show_menu()
        
        if choice == '1':
            return self.install_package()
        elif choice == '2':
            return self.create_executable()
        elif choice == '3':
            return self.create_windows_installer()
        elif choice == '4':
            return self.create_portable_version()
        elif choice == '5':
            success = True
            success &= self.install_package()
            success &= self.create_executable()
            if platform.system() == "Windows":
                success &= self.create_windows_installer()
            success &= self.create_portable_version()
            return success
        elif choice == '6':
            print("Installation cancelled")
            return True
        
        return False

def main():
    """Main function"""
    installer = BelcoinInstaller()
    
    try:
        success = installer.run()
        if success:
            print("\n🎉 Installation completed successfully!")
            print("\nNext steps:")
            print("1. Run 'belcoin' to start a node")
            print("2. Run 'belcoin-demo' to see a demonstration")
            print("3. Check the README.md for more information")
        else:
            print("\n❌ Installation failed. Please check the error messages above.")
            sys.exit(1)
            
    except KeyboardInterrupt:
        print("\n\nInstallation cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
