#!/usr/bin/env python3
"""
Helper script to install the deeprehab_pose package in other environments.
"""

import os
import sys
import shutil
from pathlib import Path

def find_wheel_file():
    """Find the wheel file in the dist directory."""
    dist_dir = Path("dist")
    if not dist_dir.exists():
        print("❌ 'dist' directory not found")
        return None
    
    wheel_files = list(dist_dir.glob("deeprehab_pose-*.whl"))
    if not wheel_files:
        print("❌ No wheel file found in dist directory")
        return None
    
    if len(wheel_files) > 1:
        print("⚠️  Multiple wheel files found. Using the first one.")
    
    wheel_file = wheel_files[0]
    print(f"✅ Found wheel file: {wheel_file}")
    return wheel_file

def copy_to_shared_location(wheel_path, destination_dir="C:\\shared-python-packages"):
    """Copy the wheel file to a shared location."""
    try:
        # Create destination directory if it doesn't exist
        os.makedirs(destination_dir, exist_ok=True)
        
        # Copy the wheel file
        destination_path = os.path.join(destination_dir, os.path.basename(wheel_path))
        shutil.copy2(wheel_path, destination_path)
        
        print(f"✅ Copied wheel file to: {destination_path}")
        return destination_path
    except Exception as e:
        print(f"❌ Failed to copy wheel file: {e}")
        return None

def generate_install_instructions(wheel_path):
    """Generate installation instructions."""
    print("\n📋 Installation Instructions:")
    print("=" * 50)
    print("To install this package in another environment:")
    print(f"  pip install {wheel_path}")
    
    print("\nFor example, in a new conda environment:")
    print("  conda create -n my_new_env python=3.9")
    print("  conda activate my_new_env")
    print(f"  pip install {wheel_path}")
    
    print("\nFor a virtual environment:")
    print("  python -m venv my_venv")
    print("  my_venv\\Scripts\\activate  # On Windows")
    print("  my_venv/bin/activate        # On Linux/Mac")
    print(f"  pip install {wheel_path}")
    
    print("\nTo verify installation in any environment:")
    print("  python -c \"from deeprehab_pose import extract_landmarks, Landmark, InvalidVideoError; print('✅ Package installed successfully')\"")

def main():
    """Main function."""
    print("📦 DeepRehab Pose Package Installation Helper")
    print("=" * 50)
    
    # Find the wheel file
    wheel_file = find_wheel_file()
    if not wheel_file:
        return 1
    
    # Copy to shared location
    shared_location = "C:\\shared-python-packages"
    copied_path = copy_to_shared_location(wheel_file, shared_location)
    
    if copied_path:
        # Generate installation instructions
        generate_install_instructions(copied_path)
        
        print(f"\n📁 Package is now available at: {copied_path}")
        print("You can use this path to install the package in any Python environment.")
    else:
        print("\n⚠️  Failed to copy to shared location, but you can still use the original path:")
        generate_install_instructions(str(wheel_file))
    
    return 0

if __name__ == "__main__":
    sys.exit(main())