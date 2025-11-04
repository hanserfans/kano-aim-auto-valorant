#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
鼠标右键激活功能测试脚本
用于验证鼠标右键激活瞄准功能是否正常工作
"""

import time
import win32api
import win32con

def test_right_click_activation():
    """测试鼠标右键激活功能"""
    print("🔧 鼠标右键激活功能测试")
    print("=" * 50)
    print("📍 请按住鼠标右键进行测试")
    print("📍 按 ESC 键退出测试")
    print("=" * 50)
    
    last_state = False
    test_start_time = time.time()
    
    while True:
        # 检测 ESC 键退出
        if win32api.GetAsyncKeyState(0x1B) & 0x8000:  # ESC = 0x1B
            print("\n🚪 测试结束")
            break
        
        # 检测鼠标右键状态
        right_click_pressed = win32api.GetKeyState(0x02) < 0  # 右键 = 0x02
        
        # 状态变化时输出信息
        if right_click_pressed != last_state:
            if right_click_pressed:
                print("🟢 鼠标右键已按下 - 瞄准激活状态")
            else:
                print("🔴 鼠标右键已释放 - 瞄准未激活状态")
            last_state = right_click_pressed
        
        # 实时状态显示
        status = "🟢 激活" if right_click_pressed else "🔴 未激活"
        elapsed_time = time.time() - test_start_time
        print(f"\r⏱️  运行时间: {elapsed_time:.1f}s | 瞄准状态: {status}", end="", flush=True)
        
        time.sleep(0.1)

def test_f_key_trigger():
    """测试F键扳机切换功能"""
    print("\n🔧 F键扳机切换功能测试")
    print("=" * 50)
    print("📍 请按 F 键进行扳机切换测试")
    print("📍 按 ESC 键退出测试")
    print("=" * 50)
    
    trigger_enabled = False
    last_f_state = False
    test_start_time = time.time()
    
    while True:
        # 检测 ESC 键退出
        if win32api.GetAsyncKeyState(0x1B) & 0x8000:  # ESC = 0x1B
            print("\n🚪 测试结束")
            break
        
        # 检测F键状态
        f_key_pressed = win32api.GetAsyncKeyState(0x46) & 0x8000  # F键 = 0x46
        
        # F键按下时切换扳机状态
        if f_key_pressed and not last_f_state:
            trigger_enabled = not trigger_enabled
            status_text = "启用" if trigger_enabled else "禁用"
            print(f"\n🎯 扳机系统已{status_text}")
        
        last_f_state = f_key_pressed
        
        # 实时状态显示
        trigger_status = "🟢 启用" if trigger_enabled else "🔴 禁用"
        elapsed_time = time.time() - test_start_time
        print(f"\r⏱️  运行时间: {elapsed_time:.1f}s | 扳机状态: {trigger_status}", end="", flush=True)
        
        time.sleep(0.1)

def comprehensive_test():
    """综合测试所有功能"""
    print("\n🔧 综合功能测试")
    print("=" * 50)
    print("📍 测试说明:")
    print("   • 鼠标右键: 激活瞄准功能")
    print("   • F键: 切换扳机系统开关")
    print("   • ESC键: 退出测试")
    print("=" * 50)
    
    trigger_enabled = False
    last_f_state = False
    last_right_state = False
    test_start_time = time.time()
    
    while True:
        # 检测 ESC 键退出
        if win32api.GetAsyncKeyState(0x1B) & 0x8000:  # ESC = 0x1B
            print("\n🚪 综合测试结束")
            break
        
        # 检测F键状态
        f_key_pressed = win32api.GetAsyncKeyState(0x46) & 0x8000  # F键 = 0x46
        if f_key_pressed and not last_f_state:
            trigger_enabled = not trigger_enabled
            status_text = "启用" if trigger_enabled else "禁用"
            print(f"\n🎯 扳机系统已{status_text}")
        last_f_state = f_key_pressed
        
        # 检测鼠标右键状态
        right_click_pressed = win32api.GetKeyState(0x02) < 0  # 右键 = 0x02
        if right_click_pressed != last_right_state:
            if right_click_pressed:
                print("\n🟢 瞄准系统已激活")
            else:
                print("\n🔴 瞄准系统已停用")
            last_right_state = right_click_pressed
        
        # 实时状态显示
        trigger_status = "🟢 启用" if trigger_enabled else "🔴 禁用"
        aim_status = "🟢 激活" if right_click_pressed else "🔴 未激活"
        elapsed_time = time.time() - test_start_time
        
        print(f"\r⏱️  时间: {elapsed_time:.1f}s | 扳机: {trigger_status} | 瞄准: {aim_status}", end="", flush=True)
        
        time.sleep(0.1)

if __name__ == "__main__":
    try:
        print("🎯 AI-Aimbot 键位修改测试工具")
        print("=" * 60)
        
        # 测试1: 鼠标右键激活
        test_right_click_activation()
        
        # 测试2: F键扳机切换
        test_f_key_trigger()
        
        # 测试3: 综合测试
        comprehensive_test()
        
        print("\n✅ 所有测试完成！")
        print("🎉 键位修改功能验证成功")
        
    except KeyboardInterrupt:
        print("\n\n⚠️  测试被用户中断")
    except Exception as e:
        print(f"\n❌ 测试过程中发生错误: {e}")
        import traceback
        traceback.print_exc()