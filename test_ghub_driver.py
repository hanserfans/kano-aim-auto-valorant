"""
G-Hub 驱动测试脚本
用于验证 mouse_driver 模块是否正常工作
"""

import time
import win32api
from mouse_driver.MouseMove import ghub_move, mouse_move

def test_import():
    """测试导入功能"""
    print("✓ 成功导入 ghub_move 和 mouse_move 函数")
    return True

def test_ghub_move():
    """测试 ghub_move 函数"""
    try:
        print("测试 ghub_move 函数...")
        ghub_move(10, 10)  # 小幅移动测试
        print("✓ ghub_move 函数调用成功")
        return True
    except Exception as e:
        print(f"✗ ghub_move 函数测试失败: {e}")
        return False

def test_mouse_move_alias():
    """测试 mouse_move 别名函数"""
    try:
        print("测试 mouse_move 别名函数...")
        mouse_move(10, 10)  # 小幅移动测试
        print("✓ mouse_move 别名函数调用成功")
        return True
    except Exception as e:
        print(f"✗ mouse_move 别名函数测试失败: {e}")
        return False

def test_right_click_trigger():
    """测试右键触发机制"""
    print("\n=== 右键触发测试 ===")
    print("请按住右键并观察鼠标是否移动...")
    print("测试将持续 10 秒，按 Ctrl+C 可提前结束")
    
    try:
        start_time = time.time()
        while time.time() - start_time < 10:
            # 检查右键状态 (0x02)
            if win32api.GetKeyState(0x02) in (-127, -128):
                print("检测到右键按下，执行鼠标移动...")
                ghub_move(5, 5)  # 小幅移动
                time.sleep(0.1)  # 避免过快移动
            time.sleep(0.01)
        print("✓ 右键触发测试完成")
        return True
    except KeyboardInterrupt:
        print("\n✓ 用户中断，右键触发测试结束")
        return True
    except Exception as e:
        print(f"✗ 右键触发测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("=== G-Hub 驱动测试开始 ===\n")
    
    # 测试导入
    if not test_import():
        return
    
    print("\n=== 基础功能测试 ===")
    
    # 测试基础功能
    ghub_success = test_ghub_move()
    alias_success = test_mouse_move_alias()
    
    if ghub_success and alias_success:
        print("\n✓ 所有基础功能测试通过！")
        
        # 询问是否进行右键触发测试
        response = input("\n是否进行右键触发测试？(y/n): ").lower().strip()
        if response in ['y', 'yes', '是']:
            test_right_click_trigger()
    else:
        print("\n✗ 基础功能测试失败，请检查：")
        print("1. Logitech G-Hub 是否已安装并运行")
        print("2. 是否有 Logitech 游戏设备连接")
        print("3. 程序是否有足够的权限")
    
    print("\n=== G-Hub 驱动测试结束 ===")

if __name__ == "__main__":
    main()