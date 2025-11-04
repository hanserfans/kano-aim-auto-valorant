#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试鼠标右键扳机功能
验证扳机系统的配置和鼠标右键检测
"""

import time
import win32api
from auto_trigger_system import get_trigger_system

def test_right_mouse_trigger():
    """测试鼠标右键扳机功能"""
    print("🔫 测试鼠标右键扳机功能")
    print("=" * 50)
    
    # 获取扳机系统
    trigger_system = get_trigger_system()
    
    print(f"📊 扳机系统状态:")
    print(f"   • 启用状态: {'✅ 启用' if trigger_system.enabled else '❌ 禁用'}")
    print(f"   • 对齐阈值: {trigger_system.alignment_threshold}像素")
    print(f"   • 冷却时间: {trigger_system.cooldown_duration}秒")
    print(f"   • 连发数量: {trigger_system.shots_per_trigger}发")
    print()
    
    print("🖱️ 请按住鼠标右键测试检测功能...")
    print("按 Ctrl+C 退出测试")
    print()
    
    try:
        last_state = False
        while True:
            # 检测鼠标右键状态
            right_mouse_pressed = win32api.GetKeyState(0x02) < 0
            
            # 只在状态改变时打印
            if right_mouse_pressed != last_state:
                if right_mouse_pressed:
                    print(f"[{time.strftime('%H:%M:%S')}] 🖱️ 鼠标右键按下 - 扳机激活条件: {'✅ 满足' if not trigger_system.is_on_cooldown() else '❌ 冷却中'}")
                    if trigger_system.is_on_cooldown():
                        remaining = trigger_system.cooldown_duration - (time.time() - trigger_system.last_fire_time)
                        print(f"                    ⏱️ 冷却剩余时间: {remaining:.1f}秒")
                else:
                    print(f"[{time.strftime('%H:%M:%S')}] 🖱️ 鼠标右键释放")
                
                last_state = right_mouse_pressed
            
            time.sleep(0.1)  # 100ms检测间隔
            
    except KeyboardInterrupt:
        print("\n\n✅ 测试结束")
        print("=" * 50)
        print("📝 测试总结:")
        print("   • 如果能看到鼠标右键按下/释放的消息，说明检测正常")
        print("   • 如果扳机系统状态为'启用'，说明配置正确")
        print("   • 在游戏中按住鼠标右键应该能触发自动射击")

if __name__ == "__main__":
    test_right_mouse_trigger()