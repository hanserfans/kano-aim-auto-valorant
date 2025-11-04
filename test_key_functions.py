#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
按键功能测试脚本
测试迁移到main_onnxfix.py中的所有按键驱动功能
"""

import time
import win32api
import win32con
from config import autoFire, pureTriggerFastMode, pureTriggerThreshold
from auto_trigger_system import get_trigger_system

def test_key_detection():
    """测试按键检测功能"""
    print("🔧 按键检测功能测试")
    print("=" * 50)
    
    print("请按以下按键进行测试（按 ESC 退出）:")
    print("1. Caps Lock - 纯扳机模式")
    print("2. 鼠标右键 - 瞄准+扳机模式")
    print("3. ESC - 退出测试")
    print()
    
    while True:
        # 检测 ESC 键退出
        if win32api.GetAsyncKeyState(0x1B) & 0x8000:  # ESC
            print("🚪 退出测试")
            break
            
        # 检测 Caps Lock
        caps_lock_pressed = win32api.GetKeyState(0x14) & 1
        if caps_lock_pressed:
            print("🔒 检测到 Caps Lock 按下 - 纯扳机模式激活")
            time.sleep(0.5)  # 防止重复打印
            
        # 检测鼠标右键
        right_mouse_down = win32api.GetAsyncKeyState(win32con.VK_RBUTTON) < 0
        if right_mouse_down:
            print("🖱️ 检测到鼠标右键按下 - 瞄准+扳机模式激活")
            time.sleep(0.5)  # 防止重复打印
            
        time.sleep(0.1)  # 减少CPU占用

def test_trigger_system():
    """测试扳机系统初始化"""
    print("\n🎯 扳机系统测试")
    print("=" * 50)
    
    try:
        trigger_system = get_trigger_system()
        print(f"✅ 扳机系统初始化成功")
        print(f"   • 启用状态: {trigger_system.enabled}")
        print(f"   • 角度阈值: {trigger_system.angle_threshold}")
        print(f"   • 对齐阈值: {trigger_system.alignment_threshold}")
        print(f"   • 冷却时间: {trigger_system.cooldown_duration}秒")
        return True
    except Exception as e:
        print(f"❌ 扳机系统初始化失败: {e}")
        return False

def test_config_loading():
    """测试配置加载"""
    print("\n⚙️ 配置加载测试")
    print("=" * 50)
    
    try:
        print(f"✅ 配置加载成功:")
        print(f"   • 自动开火: {autoFire}")
        print(f"   • 纯扳机快速模式: {pureTriggerFastMode}")
        print(f"   • 纯扳机阈值: {pureTriggerThreshold}px")
        return True
    except Exception as e:
        print(f"❌ 配置加载失败: {e}")
        return False

def main():
    """主测试函数"""
    print("🧪 main_onnxfix.py 按键功能测试")
    print("=" * 60)
    print()
    
    # 测试配置加载
    config_ok = test_config_loading()
    
    # 测试扳机系统
    trigger_ok = test_trigger_system()
    
    if config_ok and trigger_ok:
        print("\n✅ 基础系统测试通过，开始按键检测测试")
        test_key_detection()
    else:
        print("\n❌ 基础系统测试失败，请检查配置和依赖")
    
    print("\n🎉 测试完成！")

if __name__ == "__main__":
    main()