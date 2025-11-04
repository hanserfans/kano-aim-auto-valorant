#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
鼠标点击功能测试脚本
用于诊断自动开火功能中的鼠标点击问题
"""

import time
import win32api
import win32con

# 测试Arduino驱动
ARDUINO_AVAILABLE = False
arduino_driver = None

try:
    from arduino_mouse_driver import ArduinoMouseDriver
    arduino_driver = ArduinoMouseDriver()
    arduino_driver.connect()
    
    if arduino_driver.is_arduino_connected:
        print("[SUCCESS] ✅ Arduino 驱动连接成功")
        ARDUINO_AVAILABLE = True
    else:
        print("[WARNING] ❌ Arduino 驱动连接失败")
        arduino_driver = None
        ARDUINO_AVAILABLE = False
except ImportError as e:
    print(f"[WARNING] ❌ Arduino 驱动导入失败: {e}")
    arduino_driver = None
    ARDUINO_AVAILABLE = False

# 测试G-Hub驱动
GHUB_AVAILABLE = False

try:
    from mouse_driver.MouseMove import ghub_move, ghub_click
    print("[SUCCESS] ✅ G-Hub 驱动导入成功")
    GHUB_AVAILABLE = True
except ImportError as e:
    print(f"[WARNING] ❌ G-Hub 驱动导入失败: {e}")
    GHUB_AVAILABLE = False

def test_arduino_click():
    """测试Arduino点击功能"""
    print("\n🔧 测试Arduino点击功能...")
    if not ARDUINO_AVAILABLE or not arduino_driver:
        print("❌ Arduino不可用")
        return False
    
    try:
        print("⏰ 3秒后开始测试Arduino点击...")
        time.sleep(3)
        
        for i in range(3):
            print(f"🖱️ Arduino点击测试 {i+1}/3")
            success = arduino_driver.click_mouse("left")
            print(f"   结果: {'✅ 成功' if success else '❌ 失败'}")
            time.sleep(1)
        
        return True
    except Exception as e:
        print(f"❌ Arduino点击测试失败: {e}")
        return False

def test_ghub_click():
    """测试G-Hub点击功能"""
    print("\n🔧 测试G-Hub点击功能...")
    if not GHUB_AVAILABLE:
        print("❌ G-Hub不可用")
        return False
    
    try:
        print("⏰ 3秒后开始测试G-Hub点击...")
        time.sleep(3)
        
        for i in range(3):
            print(f"🖱️ G-Hub点击测试 {i+1}/3")
            ghub_click()
            print("   结果: ✅ 调用成功（无法检测实际效果）")
            time.sleep(1)
        
        return True
    except Exception as e:
        print(f"❌ G-Hub点击测试失败: {e}")
        return False

def test_win32_click():
    """测试Win32 API点击功能"""
    print("\n🔧 测试Win32 API点击功能...")
    
    try:
        print("⏰ 3秒后开始测试Win32点击...")
        time.sleep(3)
        
        for i in range(3):
            print(f"🖱️ Win32点击测试 {i+1}/3")
            # 左键点击
            win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
            win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
            print("   结果: ✅ 调用成功")
            time.sleep(1)
        
        return True
    except Exception as e:
        print(f"❌ Win32点击测试失败: {e}")
        return False

def test_unified_click_function():
    """测试统一的点击函数（模拟main_onnx.py中的click_mouse函数）"""
    print("\n🔧 测试统一点击函数...")
    
    def click_mouse(button='left'):
        """统一的鼠标点击函数，支持三层备选"""
        try:
            if ARDUINO_AVAILABLE and arduino_driver:
                # 优先使用Arduino驱动
                success = arduino_driver.click_mouse(button)
                if success:
                    print(f"[DEBUG] Arduino点击: {button}")
                    return True
                else:
                    print("[WARNING] Arduino点击失败，切换到G-Hub")
            
            if GHUB_AVAILABLE:
                # 备选方案1: G-Hub驱动
                ghub_click()
                print(f"[DEBUG] G-Hub点击: {button}")
                return True
            else:
                # 备选方案2: Win32 API
                if button == 'left':
                    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
                    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
                elif button == 'right':
                    win32api.mouse_event(win32con.MOUSEEVENTF_RIGHTDOWN, 0, 0, 0, 0)
                    win32api.mouse_event(win32con.MOUSEEVENTF_RIGHTUP, 0, 0, 0, 0)
                print(f"[DEBUG] Win32点击: {button}")
                return True
                
        except Exception as e:
            print(f"[ERROR] 鼠标点击失败: {e}")
            return False
    
    print("⏰ 3秒后开始测试统一点击函数...")
    time.sleep(3)
    
    for i in range(3):
        print(f"🖱️ 统一点击函数测试 {i+1}/3")
        success = click_mouse("left")
        print(f"   结果: {'✅ 成功' if success else '❌ 失败'}")
        time.sleep(1)

def main():
    print("🎯 鼠标点击功能诊断工具")
    print("=" * 50)
    
    # 显示当前驱动状态
    print("📊 当前驱动状态:")
    print(f"   Arduino: {'✅ 可用' if ARDUINO_AVAILABLE else '❌ 不可用'}")
    print(f"   G-Hub: {'✅ 可用' if GHUB_AVAILABLE else '❌ 不可用'}")
    print(f"   Win32: ✅ 总是可用")
    
    if ARDUINO_AVAILABLE:
        print(f"\n🔧 当前鼠标控制方法: Arduino 硬件驱动")
    elif GHUB_AVAILABLE:
        print(f"\n🔧 当前鼠标控制方法: G-Hub 驱动")
    else:
        print(f"\n🔧 当前鼠标控制方法: Win32 API")
    
    print("\n⚠️  注意事项:")
    print("   1. 请确保鼠标光标在安全位置（如桌面空白处）")
    print("   2. 测试期间会产生实际的鼠标点击")
    print("   3. 如果在游戏中测试，可能会触发游戏操作")
    print("   4. 按 Ctrl+C 可以随时中断测试")
    
    input("\n按 Enter 键开始测试...")
    
    # 依次测试各个驱动
    if ARDUINO_AVAILABLE:
        test_arduino_click()
    
    if GHUB_AVAILABLE:
        test_ghub_click()
    
    test_win32_click()
    
    # 测试统一函数
    test_unified_click_function()
    
    print("\n📋 测试完成！")
    print("💡 如果所有测试都显示成功但游戏中没有反应，可能的原因:")
    print("   1. 游戏有反作弊保护，阻止了模拟点击")
    print("   2. 需要管理员权限运行")
    print("   3. 游戏窗口没有焦点")
    print("   4. 硬件驱动配置问题")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n✅ 测试被用户中断")
    except Exception as e:
        print(f"\n❌ 测试过程中发生错误: {e}")
        import traceback
        traceback.print_exc()