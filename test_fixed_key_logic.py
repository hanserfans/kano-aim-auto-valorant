#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试修复后的按键逻辑
验证鼠标右键和Caps Lock的功能是否正确
"""

import time
import win32api
from auto_trigger_system import get_trigger_system

def test_fixed_key_logic():
    """测试修复后的按键逻辑"""
    print("🔧 测试修复后的按键逻辑...")
    print("=" * 50)
    
    # 初始化扳机系统
    trigger_system = get_trigger_system()
    print(f"✅ 扳机系统已初始化")
    print(f"   状态: {'启用' if trigger_system.enabled else '禁用'}")
    print(f"   对齐阈值: {trigger_system.alignment_threshold}像素")
    print(f"   冷却时间: {trigger_system.cooldown_duration}秒")
    print(f"   连发数量: {trigger_system.shots_per_trigger}发")
    
    print("\n🎮 按键功能测试:")
    print("   • 鼠标右键 (0x02) - 应该激活瞄准+扳机")
    print("   • Caps Lock (0x14) - 应该仅激活瞄准（不开火）")
    print("   • 按 ESC 键退出测试")
    print("\n开始监控按键状态...")
    
    last_right_mouse_state = False
    last_caps_lock_state = False
    
    try:
        while True:
            # 检查退出键
            if win32api.GetAsyncKeyState(0x1B):  # ESC键
                print("\n👋 用户按下ESC，退出测试")
                break
            
            # 检查鼠标右键状态
            right_mouse_pressed = win32api.GetKeyState(0x02) < 0
            if right_mouse_pressed != last_right_mouse_state:
                if right_mouse_pressed:
                    print(f"🖱️  鼠标右键按下 - 应该激活瞄准+扳机功能")
                    print(f"   扳机系统状态: {'启用' if trigger_system.enabled else '禁用'}")
                    print(f"   冷却状态: {'冷却中' if trigger_system.is_on_cooldown() else '可开火'}")
                else:
                    print(f"🖱️  鼠标右键释放 - 瞄准+扳机功能停止")
                last_right_mouse_state = right_mouse_pressed
            
            # 检查Caps Lock状态
            caps_lock_pressed = win32api.GetKeyState(0x14) < 0
            if caps_lock_pressed != last_caps_lock_state:
                if caps_lock_pressed:
                    print(f"⌨️  Caps Lock按下 - 应该仅激活瞄准功能（不开火）")
                else:
                    print(f"⌨️  Caps Lock释放 - 瞄准功能停止")
                last_caps_lock_state = caps_lock_pressed
            
            # 显示当前状态（每秒更新一次）
            current_time = time.time()
            if hasattr(test_fixed_key_logic, 'last_status_time'):
                if current_time - test_fixed_key_logic.last_status_time >= 3.0:
                    if right_mouse_pressed or caps_lock_pressed:
                        print(f"📊 当前状态: 右键={'按下' if right_mouse_pressed else '释放'}, "
                              f"Caps={'按下' if caps_lock_pressed else '释放'}, "
                              f"扳机={'冷却中' if trigger_system.is_on_cooldown() else '可用'}")
                    test_fixed_key_logic.last_status_time = current_time
            else:
                test_fixed_key_logic.last_status_time = current_time
            
            time.sleep(0.05)  # 50ms检查间隔
            
    except KeyboardInterrupt:
        print("\n👋 用户中断，退出测试")
    
    print("\n✅ 按键逻辑测试完成!")
    print("\n📋 预期行为总结:")
    print("   • 鼠标右键: 激活瞄准功能 + 自动扳机开火")
    print("   • Caps Lock: 仅激活瞄准功能，不会开火")
    print("   • 两个按键功能独立，可以分别使用")

if __name__ == "__main__":
    test_fixed_key_logic()