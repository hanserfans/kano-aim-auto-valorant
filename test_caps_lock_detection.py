#!/usr/bin/env python3
"""
Caps Lock 按键检测测试脚本
用于验证 GetKeyState 检测 Caps Lock 是否正常工作
"""

import win32api
import time

def test_caps_lock_detection():
    """测试 Caps Lock 按键检测"""
    print("🧪 Caps Lock 按键检测测试")
    print("请按 Caps Lock 键来测试检测功能")
    print("按 Ctrl+C 退出测试")
    print("-" * 50)
    
    last_state = False
    
    try:
        while True:
            # 使用与 main_onnxfix.py 相同的检测方式
            caps_lock_pressed = win32api.GetKeyState(0x14) & 0x0001
            
            # 检测状态变化
            if caps_lock_pressed != last_state:
                if caps_lock_pressed:
                    print("🔒 Caps Lock 激活！")
                else:
                    print("🔓 Caps Lock 关闭")
                last_state = caps_lock_pressed
            
            # 显示当前状态
            status = "🟢 激活" if caps_lock_pressed else "🔴 关闭"
            print(f"\r[实时状态] Caps Lock: {status} | 原始值: {win32api.GetKeyState(0x14):04X} | 检测值: {caps_lock_pressed}", end="")
            
            time.sleep(0.1)
            
    except KeyboardInterrupt:
        print("\n\n✅ 测试结束")

if __name__ == "__main__":
    test_caps_lock_detection()