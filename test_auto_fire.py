#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
自动开火功能测试脚本
测试不同开火键的模拟功能
"""

import time
import win32api
import win32con
from config import autoFire, autoFireShots, autoFireDelay, autoFireKey

def test_auto_fire():
    """
    测试自动开火功能
    """
    print("=== 自动开火功能测试 ===")
    print(f"配置信息:")
    print(f"  自动开火启用: {autoFire}")
    print(f"  开火次数: {autoFireShots}")
    print(f"  开火间隔: {autoFireDelay}ms")
    print(f"  开火键: {autoFireKey}")
    print()
    
    if not autoFire:
        print("❌ 自动开火功能已禁用，请在config.py中设置 autoFire = True")
        return
    
    print("🔥 开始测试自动开火...")
    print("注意：请确保鼠标指向安全区域（如记事本等）")
    print("3秒后开始测试...")
    
    for i in range(3, 0, -1):
        print(f"倒计时: {i}")
        time.sleep(1)
    
    print("\n🎯 执行自动开火测试:")
    
    try:
        for i in range(autoFireShots):
            if autoFireKey == "left_click":
                # 模拟鼠标左键点击
                win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
                time.sleep(0.01)  # 短暂按下
                win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
                print(f"[TEST] 🔥 第{i+1}发开火 (左键点击)")
            elif autoFireKey == "right_click":
                # 模拟鼠标右键点击
                win32api.mouse_event(win32con.MOUSEEVENTF_RIGHTDOWN, 0, 0, 0, 0)
                time.sleep(0.01)
                win32api.mouse_event(win32con.MOUSEEVENTF_RIGHTUP, 0, 0, 0, 0)
                print(f"[TEST] 🔥 第{i+1}发开火 (右键点击)")
            elif autoFireKey == "space":
                # 模拟空格键
                win32api.keybd_event(0x20, 0, 0, 0)  # 按下空格
                time.sleep(0.01)
                win32api.keybd_event(0x20, 0, win32con.KEYEVENTF_KEYUP, 0)  # 释放空格
                print(f"[TEST] 🔥 第{i+1}发开火 (空格键)")
            elif autoFireKey == "f":
                # 模拟F键
                win32api.keybd_event(0x46, 0, 0, 0)  # 按下F键
                time.sleep(0.01)
                win32api.keybd_event(0x46, 0, win32con.KEYEVENTF_KEYUP, 0)  # 释放F键
                print(f"[TEST] 🔥 第{i+1}发开火 (F键)")
            elif autoFireKey == "r":
                # 模拟R键
                win32api.keybd_event(0x52, 0, 0, 0)  # 按下R键
                time.sleep(0.01)
                win32api.keybd_event(0x52, 0, win32con.KEYEVENTF_KEYUP, 0)  # 释放R键
                print(f"[TEST] 🔥 第{i+1}发开火 (R键)")
            else:
                print(f"[TEST] ❌ 不支持的开火键: {autoFireKey}")
                break
            
            # 如果不是最后一发，等待指定延迟
            if i < autoFireShots - 1:
                print(f"[TEST] ⏱️ 等待 {autoFireDelay}ms...")
                time.sleep(autoFireDelay / 1000.0)  # 转换毫秒为秒
                
        print(f"\n✅ 自动开火测试完成！共模拟{autoFireShots}发")
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")

def test_different_keys():
    """
    测试不同开火键的功能
    """
    print("\n=== 测试不同开火键 ===")
    test_keys = ["left_click", "right_click", "space", "f", "r"]
    
    for key in test_keys:
        print(f"\n🔧 测试开火键: {key}")
        print("2秒后执行...")
        time.sleep(2)
        
        try:
            if key == "left_click":
                win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
                time.sleep(0.01)
                win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
                print(f"✅ {key} 测试成功")
            elif key == "right_click":
                win32api.mouse_event(win32con.MOUSEEVENTF_RIGHTDOWN, 0, 0, 0, 0)
                time.sleep(0.01)
                win32api.mouse_event(win32con.MOUSEEVENTF_RIGHTUP, 0, 0, 0, 0)
                print(f"✅ {key} 测试成功")
            elif key == "space":
                win32api.keybd_event(0x20, 0, 0, 0)
                time.sleep(0.01)
                win32api.keybd_event(0x20, 0, win32con.KEYEVENTF_KEYUP, 0)
                print(f"✅ {key} 测试成功")
            elif key == "f":
                win32api.keybd_event(0x46, 0, 0, 0)
                time.sleep(0.01)
                win32api.keybd_event(0x46, 0, win32con.KEYEVENTF_KEYUP, 0)
                print(f"✅ {key} 测试成功")
            elif key == "r":
                win32api.keybd_event(0x52, 0, 0, 0)
                time.sleep(0.01)
                win32api.keybd_event(0x52, 0, win32con.KEYEVENTF_KEYUP, 0)
                print(f"✅ {key} 测试成功")
        except Exception as e:
            print(f"❌ {key} 测试失败: {e}")

if __name__ == "__main__":
    print("🎮 自动开火功能测试工具")
    print("=" * 50)
    
    # 主要功能测试
    test_auto_fire()
    
    # 询问是否测试其他键
    print("\n" + "=" * 50)
    choice = input("是否要测试所有支持的开火键？(y/n): ").lower().strip()
    if choice in ['y', 'yes', '是']:
        test_different_keys()
    
    print("\n🎯 测试完成！")
    print("现在您可以运行 main_onnx.py 来体验自动开火功能。")
    print("记住：按住 Caps Lock 键激活瞄准，瞄准完成后会自动开火！")