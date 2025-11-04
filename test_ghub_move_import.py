#!/usr/bin/env python3
"""
简单测试脚本：验证 ghub_move 函数的导入和基本功能
"""

import sys
import ctypes

def test_ghub_move_import():
    """测试 ghub_move 函数的导入"""
    print("🔍 测试 ghub_move 函数导入...")
    
    try:
        # 测试导入
        from mouse_driver.MouseMove import ghub_move
        print("✅ ghub_move 函数导入成功")
        
        # 测试函数调用（小幅移动）
        print("🔍 测试 ghub_move 函数调用...")
        result = ghub_move(1, 1)
        print(f"✅ ghub_move 函数调用成功，返回值: {result}")
        
        # 测试回到原位
        result2 = ghub_move(-1, -1)
        print(f"✅ 回到原位成功，返回值: {result2}")
        
        return True
        
    except ImportError as e:
        print(f"❌ 导入失败: {e}")
        return False
    except Exception as e:
        print(f"❌ 函数调用失败: {e}")
        return False

def main():
    """主函数"""
    print("=" * 50)
    print("🎯 G-Hub Move 函数导入测试")
    print("=" * 50)
    
    # 检查管理员权限
    try:
        is_admin = ctypes.windll.shell32.IsUserAnAdmin()
        if not is_admin:
            print("⚠️  警告: 未以管理员权限运行，可能影响测试结果")
        else:
            print("✅ 以管理员权限运行")
    except:
        print("⚠️  无法检查管理员权限")
    
    # 运行测试
    success = test_ghub_move_import()
    
    print("=" * 50)
    if success:
        print("🎉 所有测试通过！ghub_move 函数可以正常使用")
    else:
        print("❌ 测试失败，请检查错误信息")
    print("=" * 50)

if __name__ == "__main__":
    main()