#!/usr/bin/env python3
"""
Caps Lock 键检测测试脚本
用于验证 Caps Lock 键的检测功能是否正常工作
"""

import win32api
import time
import sys

def test_caps_lock():
    """测试 Caps Lock 键检测功能"""
    print("🔧 Caps Lock 键检测测试")
    print("=" * 50)
    print("📍 请按住 Caps Lock 键进行测试")
    print("📍 按 ESC 键退出测试")
    print("=" * 50)
    
    last_state = False
    
    try:
        while True:
            # 检测 ESC 键退出
            if win32api.GetKeyState(0x1B) < 0:  # ESC = 0x1B
                print("\n👋 测试结束")
                break
            
            # 检测 Caps Lock 键状态
            caps_lock_pressed = win32api.GetKeyState(0x14) < 0  # Caps Lock = 0x14
            
            # 状态变化时输出信息
            if caps_lock_pressed != last_state:
                if caps_lock_pressed:
                    print("🟢 Caps Lock 键已按下 - 激活状态")
                else:
                    print("🔴 Caps Lock 键已释放 - 未激活状态")
                last_state = caps_lock_pressed
            
            # 实时状态显示
            status = "🟢 激活" if caps_lock_pressed else "🔴 未激活"
            print(f"\r状态: {status} | 按 ESC 退出", end="", flush=True)
            
            time.sleep(0.1)  # 100ms 检测间隔
            
    except KeyboardInterrupt:
        print("\n\n⚠️  测试被中断")
    except Exception as e:
        print(f"\n❌ 测试出错: {e}")

if __name__ == "__main__":
    test_caps_lock()