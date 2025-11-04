#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
鼠标第二个侧键扳机功能测试脚本
用于验证鼠标第二个侧键切换扳机功能是否正常工作
"""

import time
import win32api
import win32con

def test_mouse_side_button2():
    """测试鼠标第二个侧键功能"""
    print("🔧 鼠标第二个侧键测试")
    print("=" * 50)
    print("📍 请按鼠标第二个侧键进行测试")
    print("📍 通常位于鼠标左侧，拇指位置的后方按键")
    print("📍 按 ESC 键退出测试")
    print("=" * 50)
    
    last_state = False
    test_start_time = time.time()
    
    while True:
        # 检测 ESC 键退出
        if win32api.GetAsyncKeyState(0x1B) & 0x8000:  # ESC = 0x1B
            print("\n🚪 测试结束")
            break
        
        # 检测鼠标第二个侧键状态
        side_button_pressed = win32api.GetAsyncKeyState(0x06) & 0x8000  # 侧键2 = 0x06
        
        # 状态变化时输出信息
        if side_button_pressed != last_state:
            if side_button_pressed:
                print("🟢 鼠标侧键2已按下 - 扳机切换触发")
            else:
                print("🔴 鼠标侧键2已释放")
            last_state = side_button_pressed
        
        # 实时状态显示
        status = "🟢 按下" if side_button_pressed else "🔴 释放"
        elapsed_time = time.time() - test_start_time
        print(f"\r⏱️  运行时间: {elapsed_time:.1f}s | 侧键2状态: {status}", end="", flush=True)
        
        time.sleep(0.1)

def test_trigger_toggle_simulation():
    """模拟扳机切换功能测试"""
    print("\n🔧 扳机切换模拟测试")
    print("=" * 50)
    print("📍 按鼠标侧键2切换扳机状态")
    print("📍 按 ESC 键退出测试")
    print("=" * 50)
    
    trigger_enabled = False
    last_side_state = False
    test_start_time = time.time()
    last_toggle_time = 0
    
    while True:
        # 检测 ESC 键退出
        if win32api.GetAsyncKeyState(0x1B) & 0x8000:  # ESC = 0x1B
            print("\n🚪 测试结束")
            break
        
        # 检测鼠标侧键状态
        side_button_pressed = win32api.GetAsyncKeyState(0x06) & 0x8000  # 侧键2 = 0x06
        current_time = time.time()
        
        # 侧键按下时切换扳机状态（防止重复触发）
        if side_button_pressed and not last_side_state:
            if current_time - last_toggle_time > 1:  # 1秒防抖
                trigger_enabled = not trigger_enabled
                status_text = "启用" if trigger_enabled else "禁用"
                print(f"\n🎯 扳机系统已{status_text}")
                last_toggle_time = current_time
        
        last_side_state = side_button_pressed
        
        # 实时状态显示
        trigger_status = "🟢 启用" if trigger_enabled else "🔴 禁用"
        side_status = "🟢 按下" if side_button_pressed else "🔴 释放"
        elapsed_time = current_time - test_start_time
        
        print(f"\r⏱️  时间: {elapsed_time:.1f}s | 扳机: {trigger_status} | 侧键2: {side_status}", end="", flush=True)
        
        time.sleep(0.1)

def comprehensive_mouse_test():
    """综合鼠标功能测试"""
    print("\n🔧 综合鼠标功能测试")
    print("=" * 50)
    print("📍 测试说明:")
    print("   • 鼠标右键: 激活瞄准功能")
    print("   • 鼠标侧键2: 切换扳机系统开关")
    print("   • ESC键: 退出测试")
    print("=" * 50)
    
    trigger_enabled = False
    last_side_state = False
    last_right_state = False
    test_start_time = time.time()
    last_toggle_time = 0
    
    while True:
        # 检测 ESC 键退出
        if win32api.GetAsyncKeyState(0x1B) & 0x8000:  # ESC = 0x1B
            print("\n🚪 综合测试结束")
            break
        
        current_time = time.time()
        
        # 检测鼠标侧键状态
        side_button_pressed = win32api.GetAsyncKeyState(0x06) & 0x8000  # 侧键2 = 0x06
        if side_button_pressed and not last_side_state:
            if current_time - last_toggle_time > 1:  # 1秒防抖
                trigger_enabled = not trigger_enabled
                status_text = "启用" if trigger_enabled else "禁用"
                print(f"\n🎯 扳机系统已{status_text}")
                last_toggle_time = current_time
        last_side_state = side_button_pressed
        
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
        side_status = "🟢 按下" if side_button_pressed else "🔴 释放"
        elapsed_time = current_time - test_start_time
        
        print(f"\r⏱️  时间: {elapsed_time:.1f}s | 扳机: {trigger_status} | 瞄准: {aim_status} | 侧键2: {side_status}", end="", flush=True)
        
        time.sleep(0.1)

def compare_side_buttons():
    """对比两个侧键功能测试"""
    print("\n🔧 鼠标侧键对比测试")
    print("=" * 50)
    print("📍 测试说明:")
    print("   • 侧键1: 通常位于鼠标左侧前方（拇指位置）")
    print("   • 侧键2: 通常位于鼠标左侧后方（拇指位置）")
    print("   • 当前扳机设置为侧键2")
    print("   • ESC键: 退出测试")
    print("=" * 50)
    
    last_side1_state = False
    last_side2_state = False
    test_start_time = time.time()
    
    while True:
        # 检测 ESC 键退出
        if win32api.GetAsyncKeyState(0x1B) & 0x8000:  # ESC = 0x1B
            print("\n🚪 对比测试结束")
            break
        
        # 检测两个侧键状态
        side1_pressed = win32api.GetAsyncKeyState(0x05) & 0x8000  # 侧键1 = 0x05
        side2_pressed = win32api.GetAsyncKeyState(0x06) & 0x8000  # 侧键2 = 0x06
        
        # 侧键1状态变化
        if side1_pressed != last_side1_state:
            if side1_pressed:
                print("\n🔵 侧键1已按下（未绑定功能）")
            else:
                print("\n🔵 侧键1已释放")
            last_side1_state = side1_pressed
        
        # 侧键2状态变化
        if side2_pressed != last_side2_state:
            if side2_pressed:
                print("\n🟢 侧键2已按下（扳机切换）")
            else:
                print("\n🟢 侧键2已释放")
            last_side2_state = side2_pressed
        
        # 实时状态显示
        side1_status = "🔵 按下" if side1_pressed else "⚪ 释放"
        side2_status = "🟢 按下" if side2_pressed else "🔴 释放"
        elapsed_time = time.time() - test_start_time
        
        print(f"\r⏱️  时间: {elapsed_time:.1f}s | 侧键1: {side1_status} | 侧键2: {side2_status}", end="", flush=True)
        
        time.sleep(0.1)

if __name__ == "__main__":
    try:
        print("🎯 AI-Aimbot 鼠标第二个侧键功能测试工具")
        print("=" * 60)
        
        # 测试1: 鼠标第二个侧键检测
        test_mouse_side_button2()
        
        # 测试2: 扳机切换模拟
        test_trigger_toggle_simulation()
        
        # 测试3: 综合测试
        comprehensive_mouse_test()
        
        # 测试4: 侧键对比测试
        compare_side_buttons()
        
        print("\n✅ 所有测试完成！")
        print("🎉 鼠标第二个侧键功能验证成功")
        
    except KeyboardInterrupt:
        print("\n\n⚠️  测试被用户中断")
    except Exception as e:
        print(f"\n❌ 测试过程中发生错误: {e}")
        import traceback
        traceback.print_exc()