#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试修改后的auto_fire功能 - 直接发送CL命令到Arduino
"""

import time
import sys
import os

# 添加项目根目录到路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# 导入Arduino驱动
try:
    from arduino_mouse_driver import ArduinoMouseDriver
    arduino_driver = ArduinoMouseDriver()
    arduino_driver.connect()
    
    if arduino_driver.is_arduino_connected:
        print("[SUCCESS] Arduino 驱动连接成功")
        ARDUINO_AVAILABLE = True
    else:
        print("[WARNING] Arduino 驱动连接失败")
        ARDUINO_AVAILABLE = False
        arduino_driver = None
except ImportError as e:
    print(f"[WARNING] Arduino 驱动导入失败: {e}")
    ARDUINO_AVAILABLE = False
    arduino_driver = None

def test_direct_arduino_fire():
    """测试直接发送CL命令到Arduino"""
    print("\n=== 测试直接Arduino开火功能 ===")
    
    if not ARDUINO_AVAILABLE or not arduino_driver:
        print("[ERROR] Arduino不可用，无法测试")
        return False
    
    # 模拟auto_fire中的直接Arduino调用
    autoFireShots = 3
    autoFireDelay = 100  # 毫秒
    
    print(f"[TEST] 开始测试 {autoFireShots} 发直接Arduino开火...")
    
    try:
        for i in range(autoFireShots):
            print(f"\n[TEST] 第 {i+1} 发开火...")
            
            # 直接发送CL命令到Arduino
            success = False
            try:
                result = arduino_driver.click_mouse("L")
                if result.get('success', False):
                    print(f"[AUTO_FIRE] 🔥 第{i+1}发开火 (Arduino-CL)")
                    success = True
                else:
                    print(f"[AUTO_FIRE] ⚠️ Arduino开火失败: {result.get('error', 'Unknown error')}")
            except Exception as e:
                print(f"[AUTO_FIRE] ⚠️ Arduino开火异常: {e}")
            
            if not success:
                print(f"[AUTO_FIRE] ❌ 第{i+1}发开火失败")
                return False
            
            # 如果不是最后一发，等待指定延迟
            if i < autoFireShots - 1:
                time.sleep(autoFireDelay / 1000.0)  # 转换毫秒为秒
                
        print(f"\n[AUTO_FIRE] ✅ 直接Arduino开火测试完成，共{autoFireShots}发")
        return True
        
    except Exception as e:
        print(f"[ERROR] 测试过程中发生异常: {e}")
        return False

def test_command_format():
    """测试命令格式"""
    print("\n=== 测试命令格式 ===")
    
    if not ARDUINO_AVAILABLE or not arduino_driver:
        print("[ERROR] Arduino不可用，无法测试")
        return False
    
    # 测试不同的点击命令
    test_commands = [
        ("L", "左键点击"),
        ("R", "右键点击"),
        ("M", "中键点击")
    ]
    
    for command, description in test_commands:
        print(f"\n[TEST] 测试 {description} (命令: C{command})")
        try:
            result = arduino_driver.click_mouse(command)
            if result.get('success', False):
                print(f"[SUCCESS] {description} 成功")
            else:
                print(f"[FAILED] {description} 失败: {result.get('error', 'Unknown error')}")
        except Exception as e:
            print(f"[ERROR] {description} 异常: {e}")
        
        time.sleep(0.5)  # 短暂延迟

def main():
    """主测试函数"""
    print("=== Arduino直接开火功能测试 ===")
    print(f"Arduino可用: {ARDUINO_AVAILABLE}")
    
    if not ARDUINO_AVAILABLE:
        print("[ERROR] Arduino不可用，请检查连接")
        return
    
    # 测试命令格式
    test_command_format()
    
    # 等待用户确认
    input("\n按回车键开始测试直接Arduino开火功能...")
    
    # 测试直接Arduino开火
    success = test_direct_arduino_fire()
    
    if success:
        print("\n[SUCCESS] ✅ 所有测试通过！")
    else:
        print("\n[FAILED] ❌ 测试失败！")

if __name__ == "__main__":
    main()