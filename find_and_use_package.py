#!/usr/bin/env python3
"""
Script to find and demonstrate usage of the deeprehab_pose package.
"""

import sys
import os

def find_package():
    """Find and display information about the deeprehab_pose package."""
    print("🔍 查找 deeprehab_pose 包...")
    
    try:
        import deeprehab_pose
        print(f"✅ 包已找到!")
        print(f"📁 包路径: {deeprehab_pose.__file__}")
        print(f"🔢 包版本: {getattr(deeprehab_pose, '__version__', '未知')}")
        
        # Show what can be imported
        print("\n📦 可导入的组件:")
        try:
            from deeprehab_pose import extract_landmarks, Landmark, InvalidVideoError
            print("  • extract_landmarks (函数)")
            print("  • Landmark (类)")
            print("  • InvalidVideoError (异常类)")
        except ImportError as e:
            print(f"  • 导入错误: {e}")
            
        return True
    except ImportError:
        print("❌ 未找到 deeprehab_pose 包")
        print("💡 请确保已安装包:")
        print("   pip install dist/deeprehab_pose-0.1.0-py3-none-any.whl")
        return False

def demonstrate_usage():
    """Demonstrate basic usage of the package."""
    print("\n🚀 演示包的基本使用...")
    
    try:
        from deeprehab_pose import Landmark
        # Create a sample landmark
        landmark = Landmark(x=0.5, y=0.3, z=0.1, visibility=0.95)
        print(f"✅ 创建 Landmark 实例: {landmark}")
        
        print("\n🎉 包工作正常，可以用于项目开发!")
        return True
    except Exception as e:
        print(f"❌ 使用包时出错: {e}")
        return False

def show_installation_info():
    """Show how to install the package in different scenarios."""
    print("\n📋 包安装说明:")
    print("1. 在当前环境中安装:")
    print("   pip install dist/deeprehab_pose-0.1.0-py3-none-any.whl")
    print("\n2. 在其他环境中安装:")
    print("   pip install C:\\path\\to\\your\\deeprehab-pose\\dist\\deeprehab_pose-0.1.0-py3-none-any.whl")
    print("\n3. 强制重新安装:")
    print("   pip install --force-reinstall dist/deeprehab_pose-0.1.0-py3-none-any.whl")

def main():
    """Main function."""
    print("🔍 deeprehab_pose 包查找和使用工具")
    print("=" * 50)
    
    # Find package
    found = find_package()
    
    if found:
        # Demonstrate usage
        demonstrate_usage()
    else:
        # Show installation info
        show_installation_info()
    
    print("\n📖 更多信息请查看 using_the_package.md 文件")

if __name__ == "__main__":
    main()