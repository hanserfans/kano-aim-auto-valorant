#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
自动开火与Arduino键盘控制集成测试
测试开火前强制释放WASD键的功能
"""

import time
import sys
import os

# 添加项目根目录到路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_arduino_keyboard_integration():
    """测试Arduino键盘控制器集成"""
    print("🧪 Arduino键盘控制器集成测试")
    print("="*60)
    
    try:
        from arduino_keyboard_controller import ArduinoKeyboardController
        
        # 初始化Arduino键盘控制器
        print("📱 初始化Arduino键盘控制器...")
        keyboard = ArduinoKeyboardController()
        
        if keyboard.is_connected():
            print("✅ Arduino键盘控制器连接成功")
            
            # 测试WASD键释放
            print("\n🎮 测试WASD键释放功能...")
            wasd_keys = ['w', 'a', 's', 'd']
            
            for key in wasd_keys:
                print(f"🔄 释放 {key.upper()} 键...")
                keyboard.release_key(key)
                time.sleep(0.1)
            
            print("✅ WASD键释放测试完成")
            
            # 测试状态查询
            print("\n📊 查询Arduino状态...")
            status = keyboard.query_arduino_status()
            print(f"Arduino状态: {status}")
            
        else:
            print("❌ Arduino键盘控制器连接失败")
            return False
            
    except ImportError as e:
        print(f"❌ Arduino键盘控制器导入失败: {e}")
        return False
    except Exception as e:
        print(f"❌ 测试过程中发生错误: {e}")
        return False
    
    return True

def test_auto_trigger_system():
    """测试自动扳机系统的键盘控制集成"""
    print("\n🎯 自动扳机系统键盘控制集成测试")
    print("="*60)
    
    try:
        from auto_trigger_system import get_trigger_system
        
        # 获取扳机系统实例
        trigger_system = get_trigger_system()
        
        print("📊 扳机系统状态:")
        print(f"   • 启用状态: {'✅ 启用' if trigger_system.enabled else '❌ 禁用'}")
        print(f"   • Arduino键盘可用: {'✅ 是' if hasattr(trigger_system, 'arduino_keyboard') and trigger_system.arduino_keyboard else '❌ 否'}")
        print(f"   • 键盘释放持续时间: {getattr(trigger_system, 'keyboard_release_duration', 'N/A')}s")
        print(f"   • 使用Arduino键盘: {'✅ 是' if getattr(trigger_system, 'use_arduino_keyboard', False) else '❌ 否'}")
        
        # 测试强制释放WASD键功能
        if hasattr(trigger_system, '_force_release_wasd_keys'):
            print("\n🔄 测试强制释放WASD键功能...")
            trigger_system._force_release_wasd_keys()
            print("✅ 强制释放WASD键测试完成")
        else:
            print("❌ 强制释放WASD键功能不可用")
            return False
            
    except Exception as e:
        print(f"❌ 扳机系统测试失败: {e}")
        return False
    
    return True

def test_main_onnx_integration():
    """测试main_onnx.py中的集成"""
    print("\n🚀 main_onnx.py集成测试")
    print("="*60)
    
    try:
        # 导入main_onnx模块
        import main_onnx
        
        # 检查Arduino键盘控制器是否可用
        arduino_keyboard_available = getattr(main_onnx, 'ARDUINO_KEYBOARD_AVAILABLE', False)
        arduino_keyboard = getattr(main_onnx, 'arduino_keyboard', None)
        
        print(f"📊 main_onnx.py状态:")
        print(f"   • Arduino键盘可用: {'✅ 是' if arduino_keyboard_available else '❌ 否'}")
        print(f"   • Arduino键盘实例: {'✅ 已创建' if arduino_keyboard else '❌ 未创建'}")
        
        # 测试强制释放WASD键功能
        if hasattr(main_onnx, 'force_release_wasd_keys'):
            print("\n🔄 测试main_onnx强制释放WASD键功能...")
            main_onnx.force_release_wasd_keys()
            print("✅ main_onnx强制释放WASD键测试完成")
        else:
            print("❌ main_onnx强制释放WASD键功能不可用")
            return False
            
    except Exception as e:
        print(f"❌ main_onnx集成测试失败: {e}")
        return False
    
    return True

def run_comprehensive_test():
    """运行综合测试"""
    print("🔬 自动开火与Arduino键盘控制集成综合测试")
    print("="*80)
    
    test_results = []
    
    # 1. 测试Arduino键盘控制器
    print("\n1️⃣ Arduino键盘控制器测试")
    result1 = test_arduino_keyboard_integration()
    test_results.append(("Arduino键盘控制器", result1))
    
    # 2. 测试自动扳机系统集成
    print("\n2️⃣ 自动扳机系统集成测试")
    result2 = test_auto_trigger_system()
    test_results.append(("自动扳机系统集成", result2))
    
    # 3. 测试main_onnx.py集成
    print("\n3️⃣ main_onnx.py集成测试")
    result3 = test_main_onnx_integration()
    test_results.append(("main_onnx.py集成", result3))
    
    # 输出测试结果
    print("\n📋 测试结果汇总")
    print("="*60)
    
    all_passed = True
    for test_name, result in test_results:
        status = "✅ 通过" if result else "❌ 失败"
        print(f"   • {test_name}: {status}")
        if not result:
            all_passed = False
    
    print("\n" + "="*60)
    if all_passed:
        print("🎉 所有测试通过！自动开火与Arduino键盘控制集成成功！")
        print("\n💡 功能说明:")
        print("   • 自动开火前会强制释放WASD键")
        print("   • 优先使用Arduino硬件控制，备用Win32 API")
        print("   • 释放后等待0.1秒确保键盘状态稳定")
        print("   • 支持auto_trigger_system和main_onnx两个模块")
    else:
        print("❌ 部分测试失败，请检查配置和连接")
    
    return all_passed

if __name__ == "__main__":
    try:
        success = run_comprehensive_test()
        
        if success:
            print("\n🚀 可以开始使用集成后的自动开火功能了！")
            print("📝 使用说明:")
            print("   1. 确保Arduino键盘驱动已烧录并连接")
            print("   2. 启动main_onnx.py")
            print("   3. 开火时会自动释放WASD键避免移动干扰")
        else:
            print("\n🔧 请根据测试结果修复问题后重试")
            
    except KeyboardInterrupt:
        print("\n\n⏹️ 测试被用户中断")
    except Exception as e:
        print(f"\n❌ 测试过程中发生未预期的错误: {e}")
        import traceback
        traceback.print_exc()