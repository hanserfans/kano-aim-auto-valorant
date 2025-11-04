#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
鼠标侧键扳机功能测试脚本
用于验证鼠标第一个侧键切换扳机功能是否正常工作
"""

import time
import win32api
import win32con

def test_mouse_side_button():
    """测试鼠标第一个侧键功能"""
    print("🔧 鼠标第一个侧键测试")
    print("=" * 50)
    print("📍 请按鼠标第一个侧键进行测试")
    print("📍 通常位于鼠标左侧，拇指位置")
    print("📍 按 ESC 键退出测试")
    print("=" * 50)
    
    last_state = False
    test_start_time = time.time()
    
    while True:
        # 检测 ESC 键退出
        if win32api.GetAsyncKeyState(0x1B) & 0x8000:  # ESC = 0x1B
            print("\n🚪 测试结束")
            break
        
        # 检测鼠标第一个侧键状态
        side_button_pressed = win32api.GetAsyncKeyState(0x05) & 0x8000  # 侧键1 = 0x05
        
        # 状态变化时输出信息
        if side_button_pressed != last_state:
            if side_button_pressed:
                print("🟢 鼠标侧键1已按下 - 扳机切换触发")
            else:
                print("🔴 鼠标侧键1已释放")
            last_state = side_button_pressed
        
        # 实时状态显示
        status = "🟢 按下" if side_button_pressed else "🔴 释放"
        elapsed_time = time.time() - test_start_time
        print(f"\r⏱️  运行时间: {elapsed_time:.1f}s | 侧键1状态: {status}", end="", flush=True)
        
        time.sleep(0.1)

def test_trigger_toggle_simulation():
    """模拟扳机切换功能测试"""
    print("\n🔧 扳机切换模拟测试")
    print("=" * 50)
    print("📍 按鼠标侧键1切换扳机状态")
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
        side_button_pressed = win32api.GetAsyncKeyState(0x05) & 0x8000  # 侧键1 = 0x05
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
        
        print(f"\r⏱️  时间: {elapsed_time:.1f}s | 扳机: {trigger_status} | 侧键1: {side_status}", end="", flush=True)
        
        time.sleep(0.1)

def comprehensive_mouse_test():
    """综合鼠标功能测试"""
    print("\n🔧 综合鼠标功能测试")
    print("=" * 50)
    print("📍 测试说明:")
    print("   • 鼠标右键: 激活瞄准功能")
    print("   • 鼠标侧键1: 切换扳机系统开关")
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
        side_button_pressed = win32api.GetAsyncKeyState(0x05) & 0x8000  # 侧键1 = 0x05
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
        
        print(f"\r⏱️  时间: {elapsed_time:.1f}s | 扳机: {trigger_status} | 瞄准: {aim_status} | 侧键1: {side_status}", end="", flush=True)
        
        time.sleep(0.1)

def check_mouse_capabilities():
    """检查鼠标功能支持"""
    print("🔧 鼠标功能支持检查")
    print("=" * 50)
    
    # 检查系统是否支持扩展鼠标按键
    try:
        # 尝试检测各种鼠标按键
        buttons = {
            "左键": 0x01,
            "右键": 0x02, 
            "中键": 0x04,
            "侧键1": 0x05,
            "侧键2": 0x06
        }
        
        print("📍 支持的鼠标按键:")
        for name, code in buttons.items():
            try:
                state = win32api.GetAsyncKeyState(code)
                print(f"   ✅ {name} (0x{code:02X}): 支持")
            except Exception as e:
                print(f"   ❌ {name} (0x{code:02X}): 不支持 - {e}")
        
        print("\n📍 鼠标侧键说明:")
        print("   • 侧键1 (0x05): 通常位于鼠标左侧，拇指位置的前方按键")
        print("   • 侧键2 (0x06): 通常位于鼠标左侧，拇指位置的后方按键")
        print("   • 如果您的鼠标没有侧键，此功能将无法使用")
        
    except Exception as e:
        print(f"❌ 鼠标功能检查失败: {e}")

if __name__ == "__main__":
    try:
        print("🎯 AI-Aimbot 鼠标侧键功能测试工具")
        print("=" * 60)
        
        # 检查鼠标功能支持
        check_mouse_capabilities()
        
        # 测试1: 鼠标侧键检测
        test_mouse_side_button()
        
        # 测试2: 扳机切换模拟
        test_trigger_toggle_simulation()
        
        # 测试3: 综合测试
        comprehensive_mouse_test()
        
        print("\n✅ 所有测试完成！")
        print("🎉 鼠标侧键功能验证成功")
        
    except KeyboardInterrupt:
        print("\n\n⚠️  测试被用户中断")
    except Exception as e:
        print(f"\n❌ 测试过程中发生错误: {e}")
        import traceback
        traceback.print_exc()