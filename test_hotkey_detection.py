#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
快捷键检测测试脚本
用于验证 Ctrl 键是否能被正确检测
"""

import win32api
import time
import sys

def test_hotkey_detection():
    """测试快捷键检测功能"""
    print("=" * 60)
    print("🔧 快捷键检测测试脚本")
    print("=" * 60)
    print("📋 测试说明:")
    print("   • 此脚本将实时监测 Ctrl 键")
    print("   • 当检测到按键时会显示提示信息")
    print("   • 按 ESC 键退出测试")
    print("=" * 60)
    print()
    
    print("🚀 开始监测快捷键...")
    print("💡 请按住 Ctrl 键进行测试")
    print("⚠️  按 ESC 键退出")
    print()
    
    last_state = False
    
    try:
        while True:
            # 检查 ESC 键退出
            if win32api.GetKeyState(0x1B) < 0:  # ESC = 0x1B
                print("\n👋 检测到 ESC 键，退出测试...")
                break
            
            # 检查 Ctrl 键 (Ctrl=0x11)
            ctrl_pressed = win32api.GetKeyState(0x11) < 0
            hotkey_active = ctrl_pressed
            
            # 只在状态改变时输出信息
            if hotkey_active != last_state:
                if hotkey_active:
                    print("✅ 检测到 Ctrl 键被按下！")
                    print(f"   Ctrl 状态: {ctrl_pressed}")
                    print(f"   时间: {time.strftime('%H:%M:%S')}")
                else:
                    print("❌ Ctrl 键已松开")
                    print(f"   时间: {time.strftime('%H:%M:%S')}")
                print()
                
                last_state = hotkey_active
            
            # 显示实时状态（每秒更新一次）
            if int(time.time()) % 1 == 0:
                status = "🟢 激活" if hotkey_active else "🔴 未激活"
                print(f"\r状态: {status} | Ctrl: {ctrl_pressed}", end="", flush=True)
            
            time.sleep(0.01)  # 10ms 检测间隔
            
    except KeyboardInterrupt:
        print("\n\n👋 程序被用户中断")
    except Exception as e:
        print(f"\n❌ 发生错误: {e}")
    
    print("\n🏁 测试结束")

if __name__ == "__main__":
    test_hotkey_detection()