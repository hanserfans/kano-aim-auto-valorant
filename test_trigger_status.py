#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
扳机系统状态测试脚本
用于验证扳机系统的配置和Arduino驱动集成状态
"""

import time
import win32api
from auto_trigger_system import get_trigger_system

def test_trigger_system_status():
    """测试扳机系统状态"""
    print("\n" + "="*60)
    print("🎯 扳机系统状态测试")
    print("="*60)
    
    # 获取扳机系统实例
    trigger_system = get_trigger_system()
    
    # 显示扳机系统状态
    print(f"📊 扳机系统详细状态:")
    print(f"   • 启用状态: {'✅ 启用' if trigger_system.enabled else '❌ 禁用'}")
    print(f"   • 对齐阈值: {trigger_system.alignment_threshold} 像素")
    print(f"   • 冷却时间: {trigger_system.cooldown_duration} 秒")
    print(f"   • 连发数量: {trigger_system.shots_per_trigger} 发")
    print(f"   • 总触发次数: {getattr(trigger_system, 'trigger_count', 0)}")
    print(f"   • 总射击次数: {getattr(trigger_system, 'shot_count', 0)}")
    print(f"   • 冷却状态: {'❄️ 冷却中' if trigger_system.is_on_cooldown() else '🔥 可触发'}")
    
    # 检查Arduino驱动状态
    print(f"\n🔧 Arduino驱动集成状态:")
    if hasattr(trigger_system, 'arduino_driver') and trigger_system.arduino_driver:
        print(f"   • Arduino驱动: ✅ 已集成")
        print(f"   • 连接状态: {'✅ 已连接' if trigger_system.arduino_driver.is_arduino_connected else '❌ 未连接'}")
        if hasattr(trigger_system.arduino_driver, 'port'):
            print(f"   • 串口: {trigger_system.arduino_driver.port}")
        if hasattr(trigger_system.arduino_driver, 'baudrate'):
            print(f"   • 波特率: {trigger_system.arduino_driver.baudrate}")
    else:
        print(f"   • Arduino驱动: ❌ 未集成")
    
    # 检查G-Hub驱动状态
    print(f"\n🖱️ G-Hub驱动状态:")
    if hasattr(trigger_system, 'ghub_available'):
        print(f"   • G-Hub驱动: {'✅ 可用' if trigger_system.ghub_available else '❌ 不可用'}")
    else:
        print(f"   • G-Hub驱动: ❓ 状态未知")
    
    return trigger_system

def test_activation_keys():
    """测试激活键检测"""
    print(f"\n⌨️ 激活键检测测试:")
    print("   • 鼠标右键: 激活瞄准+扳机功能")
    print("   • Caps Lock: 仅激活瞄准功能")
    print("   • 按 ESC 键退出测试")
    print("\n开始检测激活键状态...")
    
    try:
        while True:
            # 检测激活键状态
            caps_lock_pressed = win32api.GetKeyState(0x14) < 0  # Caps Lock
            right_mouse_pressed = win32api.GetKeyState(0x02) < 0  # 鼠标右键
            esc_pressed = win32api.GetKeyState(0x1B) < 0  # ESC键
            
            if esc_pressed:
                print("\n✅ 用户按下ESC键，退出测试")
                break
            
            if right_mouse_pressed:
                print(f"[{time.strftime('%H:%M:%S')}] 🖱️ 鼠标右键按下 - 瞄准+扳机激活")
            elif caps_lock_pressed:
                print(f"[{time.strftime('%H:%M:%S')}] ⌨️ Caps Lock按下 - 仅瞄准激活")
            
            time.sleep(0.1)
            
    except KeyboardInterrupt:
        print("\n✅ 测试被用户中断")

def main():
    """主函数"""
    print("🚀 开始扳机系统状态测试...")
    
    # 测试扳机系统状态
    trigger_system = test_trigger_system_status()
    
    # 显示使用说明
    print(f"\n📖 使用说明:")
    print("1. 确保扳机系统已启用（如果未启用，可按鼠标侧键2切换）")
    print("2. 按住鼠标右键激活瞄准+扳机功能")
    print("3. 按住Caps Lock仅激活瞄准功能（不开火）")
    print("4. 当目标与准星对齐时，扳机系统会自动开火")
    
    # 询问是否进行激活键测试
    print(f"\n❓ 是否进行激活键检测测试？(y/n): ", end="")
    try:
        choice = input().lower().strip()
        if choice in ['y', 'yes', '是', '']:
            test_activation_keys()
    except:
        pass
    
    print(f"\n✅ 测试完成")
    print(f"💡 提示: 如果扳机系统未开火，请确保:")
    print("   1. 按住鼠标右键激活扳机功能")
    print("   2. 目标与准星的距离小于 {:.1f} 像素".format(trigger_system.alignment_threshold))
    print("   3. 扳机系统未处于冷却状态")
    print("   4. Arduino驱动已正确连接（如果使用Arduino）")

if __name__ == "__main__":
    main()