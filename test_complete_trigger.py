#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
完整的自动扳机功能测试
模拟实际使用场景，测试整个触发流程
"""

import time
import win32api
import win32con
from auto_trigger_system import AutoTriggerSystem
from arduino_mouse_driver import ArduinoMouseDriver

def test_activation_keys():
    """测试激活键检测"""
    print("🔍 测试激活键检测...")
    
    # 检测右键状态
    right_mouse_state = win32api.GetKeyState(win32con.VK_RBUTTON)
    caps_lock_state = win32api.GetKeyState(win32con.VK_CAPITAL)
    
    print(f"   • 右键状态: {right_mouse_state} ({'按下' if right_mouse_state < 0 else '未按下'})")
    print(f"   • Caps Lock状态: {caps_lock_state} ({'开启' if caps_lock_state & 1 else '关闭'})")
    
    return right_mouse_state < 0, caps_lock_state & 1

def simulate_target_detection():
    """模拟目标检测"""
    print("🎯 模拟目标检测...")
    
    # 模拟目标在屏幕中心附近
    target_x, target_y = 960, 540  # 1920x1080屏幕中心
    screen_center_x, screen_center_y = 960, 540
    
    # 计算偏移
    offset_x = target_x - screen_center_x
    offset_y = target_y - screen_center_y
    distance = (offset_x**2 + offset_y**2)**0.5
    
    print(f"   • 目标位置: ({target_x}, {target_y})")
    print(f"   • 屏幕中心: ({screen_center_x}, {screen_center_y})")
    print(f"   • 偏移距离: {distance:.1f}px")
    
    return target_x, target_y, distance

def test_trigger_conditions(trigger_system, distance):
    """测试触发条件"""
    print("⚙️ 测试触发条件...")
    
    # 检查系统状态
    is_enabled = trigger_system.enabled
    is_on_cooldown = trigger_system.is_on_cooldown()
    is_aligned = distance <= trigger_system.alignment_threshold
    
    print(f"   • 系统启用: {'✅' if is_enabled else '❌'}")
    print(f"   • 冷却状态: {'❄️ 冷却中' if is_on_cooldown else '🔥 可触发'}")
    print(f"   • 对准状态: {'✅ 已对准' if is_aligned else f'❌ 偏离 {distance:.1f}px (阈值: {trigger_system.alignment_threshold}px)'}")
    
    return is_enabled and not is_on_cooldown and is_aligned

def test_manual_fire(trigger_system):
    """测试手动触发"""
    print("🔫 测试手动触发...")
    
    try:
        # 直接调用fire_shots方法
        result = trigger_system.fire_shots()
        print(f"   • 触发结果: {'✅ 成功' if result else '❌ 失败'}")
        return result
    except Exception as e:
        print(f"   • 触发错误: {e}")
        return False

def main():
    print("🚀 开始完整的自动扳机功能测试")
    print("=" * 50)
    
    # 初始化系统
    print("📡 初始化系统...")
    try:
        arduino_driver = ArduinoMouseDriver()
        trigger_system = AutoTriggerSystem(arduino_driver)
        print("   ✅ 系统初始化成功")
    except Exception as e:
        print(f"   ❌ 系统初始化失败: {e}")
        return
    
    print()
    
    # 显示系统状态
    print("📊 系统状态:")
    print(f"   • 启用状态: {'✅ 启用' if trigger_system.enabled else '❌ 禁用'}")
    print(f"   • 对准阈值: {trigger_system.alignment_threshold}px")
    print(f"   • 连发数量: {trigger_system.shots_per_trigger}发")
    print(f"   • 冷却时间: {trigger_system.cooldown_duration}秒")
    print()
    
    # 测试激活键
    right_pressed, caps_on = test_activation_keys()
    print()
    
    # 模拟目标检测
    target_x, target_y, distance = simulate_target_detection()
    print()
    
    # 测试触发条件
    can_trigger = test_trigger_conditions(trigger_system, distance)
    print()
    
    # 如果不能触发，分析原因
    if not can_trigger:
        print("❌ 无法触发，原因分析:")
        if not trigger_system.enabled:
            print("   • 系统未启用 - 请按鼠标侧键2启用")
        if trigger_system.is_on_cooldown():
            print("   • 系统在冷却中 - 请等待冷却结束")
        if distance > trigger_system.alignment_threshold:
            print(f"   • 目标未对准 - 偏离{distance:.1f}px，需要≤{trigger_system.alignment_threshold}px")
        if not right_pressed:
            print("   • 右键未按下 - 请按住右键激活瞄准")
        print()
    
    # 强制启用系统进行测试
    if not trigger_system.enabled:
        print("🔧 强制启用系统进行测试...")
        trigger_system.enabled = True
        print("   ✅ 系统已启用")
        print()
    
    # 测试手动触发
    fire_result = test_manual_fire(trigger_system)
    print()
    
    # 最终状态
    print("📈 测试结果总结:")
    print(f"   • Arduino连接: {'✅' if arduino_driver.is_arduino_connected else '❌'}")
    print(f"   • 系统启用: {'✅' if trigger_system.enabled else '❌'}")
    print(f"   • 手动触发: {'✅' if fire_result else '❌'}")
    print(f"   • 激活键状态: 右键{'✅' if right_pressed else '❌'} Caps{'✅' if caps_on else '❌'}")
    
    # 给出建议
    print("\n💡 使用建议:")
    print("   1. 确保按住右键激活瞄准功能")
    print("   2. 按鼠标侧键2启用/禁用自动扳机")
    print("   3. 目标需要在对准阈值内才会触发")
    print("   4. 注意冷却时间，避免过度触发")

if __name__ == "__main__":
    main()