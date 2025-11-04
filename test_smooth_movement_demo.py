#!/usr/bin/env python3
"""
平滑移动测试脚本
用于验证右键平滑移动功能的效果
"""

import time
import win32api
import win32con
from smooth_mouse_movement import create_smooth_movement_system
from non_blocking_smooth_movement import create_non_blocking_smooth_movement_system

# 导入Arduino驱动（如果可用）
try:
    from arduino_mouse_driver import ArduinoMouseDriver
    arduino_driver = ArduinoMouseDriver()
    ARDUINO_AVAILABLE = arduino_driver.connect()
    if ARDUINO_AVAILABLE:
        print("[TEST] ✅ Arduino 驱动连接成功")
    else:
        print("[TEST] ❌ Arduino 驱动连接失败")
        arduino_driver = None
except Exception as e:
    print(f"[TEST] ❌ Arduino 驱动导入失败: {e}")
    ARDUINO_AVAILABLE = False
    arduino_driver = None

# 导入G-Hub驱动（如果可用）
try:
    from ghub_mouse import ghub_move
    GHUB_AVAILABLE = True
    print("[TEST] ✅ G-Hub 驱动导入成功")
except Exception as e:
    print(f"[TEST] ❌ G-Hub 驱动导入失败: {e}")
    GHUB_AVAILABLE = False

def move_mouse_direct(x, y):
    """直接鼠标移动函数"""
    try:
        if ARDUINO_AVAILABLE and arduino_driver:
            success = arduino_driver.move_mouse(x, y)
            if success:
                return True
        
        if GHUB_AVAILABLE:
            ghub_move(int(x), int(y))
            return True
        else:
            win32api.mouse_event(win32con.MOUSEEVENTF_MOVE, int(x), int(y), 0, 0)
            return True
            
    except Exception as e:
        print(f"[TEST] 移动失败: {e}")
        return False

def test_movement_comparison():
    """测试机械移动 vs 平滑移动的对比"""
    print("\n=== 平滑移动测试开始 ===")
    
    # 创建平滑移动系统
    try:
        non_blocking_smooth = create_non_blocking_smooth_movement_system(move_mouse_direct)
        smooth_system = create_smooth_movement_system(move_mouse_direct)
        print("[TEST] ✅ 平滑移动系统创建成功")
    except Exception as e:
        print(f"[TEST] ❌ 平滑移动系统创建失败: {e}")
        return
    
    # 测试移动距离
    test_moves = [
        (50, 0, "右移50像素"),
        (0, 50, "下移50像素"),
        (-50, 0, "左移50像素"),
        (0, -50, "上移50像素"),
        (30, 30, "右下移动"),
        (-30, -30, "左上移动")
    ]
    
    print("\n🔧 请按以下键进行测试:")
    print("1 - 机械移动测试")
    print("2 - 阻塞平滑移动测试")
    print("3 - 非阻塞平滑移动测试")
    print("4 - 连续移动对比测试")
    print("ESC - 退出测试")
    
    while True:
        # 检查按键
        if win32api.GetAsyncKeyState(0x31) & 0x8000:  # 按键1
            print("\n🤖 机械移动测试:")
            for dx, dy, desc in test_moves:
                print(f"  {desc}...")
                move_mouse_direct(dx, dy)
                time.sleep(0.5)
            print("  机械移动测试完成")
            time.sleep(1)
            
        elif win32api.GetAsyncKeyState(0x32) & 0x8000:  # 按键2
            print("\n🌊 阻塞平滑移动测试:")
            for dx, dy, desc in test_moves:
                print(f"  {desc}...")
                smooth_system.smooth_move_to_target(dx, dy)
                time.sleep(0.3)
            print("  阻塞平滑移动测试完成")
            time.sleep(1)
            
        elif win32api.GetAsyncKeyState(0x33) & 0x8000:  # 按键3
            print("\n⚡ 非阻塞平滑移动测试:")
            for dx, dy, desc in test_moves:
                print(f"  {desc}...")
                non_blocking_smooth.move_to_target(dx, dy)
                time.sleep(0.3)
            print("  非阻塞平滑移动测试完成")
            time.sleep(1)
            
        elif win32api.GetAsyncKeyState(0x34) & 0x8000:  # 按键4
            print("\n🔄 连续移动对比测试:")
            
            # 机械移动
            print("  机械移动 - 连续移动:")
            start_time = time.time()
            for i in range(5):
                move_mouse_direct(20, 0)
                time.sleep(0.05)
            mechanical_time = time.time() - start_time
            
            time.sleep(1)
            
            # 非阻塞平滑移动
            print("  非阻塞平滑移动 - 连续移动:")
            start_time = time.time()
            for i in range(5):
                non_blocking_smooth.move_to_target(20, 0)
                time.sleep(0.05)
            smooth_time = time.time() - start_time
            
            print(f"  机械移动耗时: {mechanical_time:.2f}秒")
            print(f"  平滑移动耗时: {smooth_time:.2f}秒")
            print("  连续移动对比测试完成")
            time.sleep(1)
            
        elif win32api.GetAsyncKeyState(0x1B) & 0x8000:  # ESC键
            print("\n👋 测试结束")
            break
            
        time.sleep(0.1)

if __name__ == "__main__":
    test_movement_comparison()