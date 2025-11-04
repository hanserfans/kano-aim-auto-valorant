#!/usr/bin/env python3
"""
WASD释放检测功能测试脚本

测试开火前WASD键释放检测功能的准确性和有效性
"""

import time
import sys
import os

# 添加项目根目录到路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_wasd_silence_controller():
    """测试WASD静默期控制器的键状态检测功能"""
    print("=" * 60)
    print("🧪 测试 WASD静默期控制器键状态检测功能")
    print("=" * 60)
    
    try:
        from wasd_silence_controller import WASDSilenceController
        controller = WASDSilenceController()
        
        print("✅ WASD静默期控制器初始化成功")
        
        # 测试WASD键状态检测
        print("\n📋 测试WASD键状态检测...")
        wasd_states = controller.get_wasd_states()
        print(f"当前WASD键状态: {wasd_states}")
        
        # 测试是否所有键都释放
        all_released = controller.are_wasd_keys_released()
        print(f"所有WASD键是否释放: {all_released}")
        
        # 测试开火准备验证
        print("\n🎯 测试开火准备验证...")
        ready_to_fire = controller.verify_ready_to_fire(force_release=True, wait_timeout=1.0)
        print(f"是否准备好开火: {ready_to_fire}")
        
        return True
        
    except Exception as e:
        print(f"❌ WASD静默期控制器测试失败: {e}")
        return False

def test_auto_trigger_integration():
    """测试自动扳机系统的WASD释放检测集成"""
    print("\n" + "=" * 60)
    print("🧪 测试 自动扳机系统WASD释放检测集成")
    print("=" * 60)
    
    try:
        from auto_trigger_system import get_trigger_system
        trigger_system = get_trigger_system()
        
        print("✅ 自动扳机系统初始化成功")
        
        # 检查WASD静默期控制器是否已集成
        if hasattr(trigger_system, 'wasd_silence_controller') and trigger_system.wasd_silence_controller:
            print("✅ WASD静默期控制器已集成到自动扳机系统")
            
            # 测试开火前检测
            print("\n🎯 测试开火前WASD键检测...")
            # 模拟目标对齐情况下的开火检测
            # 注意：这里不会真正开火，只是测试检测逻辑
            result = trigger_system.check_and_fire(
                target_x=0.5, target_y=0.5,  # 目标在中心
                detection_center=(0.5, 0.5),  # 检测中心
                headshot_offset=0.0,
                game_fov=103.0,
                detection_size=320,
                game_width=2560,
                game_height=1600
            )
            print(f"开火检测结果: {result}")
            
        else:
            print("❌ WASD静默期控制器未集成到自动扳机系统")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ 自动扳机系统测试失败: {e}")
        return False

def test_main_onnx_integration():
    """测试main_onnx.py中的WASD释放检测集成"""
    print("\n" + "=" * 60)
    print("🧪 测试 main_onnx.py WASD释放检测集成")
    print("=" * 60)
    
    try:
        # 导入main_onnx模块
        import main_onnx
        
        print("✅ main_onnx模块导入成功")
        
        # 检查WASD静默期控制器是否可用
        if hasattr(main_onnx, 'WASD_SILENCE_AVAILABLE') and main_onnx.WASD_SILENCE_AVAILABLE:
            print("✅ WASD静默期控制器在main_onnx中可用")
            
            if hasattr(main_onnx, 'wasd_silence_controller') and main_onnx.wasd_silence_controller:
                print("✅ WASD静默期控制器实例已创建")
                
                # 测试验证功能
                print("\n🎯 测试main_onnx中的开火准备验证...")
                ready = main_onnx.wasd_silence_controller.verify_ready_to_fire(force_release=False, wait_timeout=0.5)
                print(f"开火准备状态: {ready}")
                
            else:
                print("❌ WASD静默期控制器实例未创建")
                return False
        else:
            print("❌ WASD静默期控制器在main_onnx中不可用")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ main_onnx集成测试失败: {e}")
        return False

def interactive_test():
    """交互式测试 - 让用户按下WASD键进行测试"""
    print("\n" + "=" * 60)
    print("🎮 交互式WASD键检测测试")
    print("=" * 60)
    
    try:
        from wasd_silence_controller import WASDSilenceController
        controller = WASDSilenceController()
        
        print("请按照提示进行测试：")
        print("1. 首先确保所有WASD键都释放")
        print("2. 然后按下一个或多个WASD键")
        print("3. 观察检测结果")
        print("4. 按Ctrl+C退出测试")
        
        while True:
            try:
                # 检测当前状态
                wasd_states = controller.get_wasd_states()
                all_released = controller.are_wasd_keys_released()
                
                # 显示状态
                status_str = f"W:{wasd_states['W']} A:{wasd_states['A']} S:{wasd_states['S']} D:{wasd_states['D']}"
                release_status = "✅ 全部释放" if all_released else "❌ 有键被按下"
                
                print(f"\r当前状态: {status_str} | {release_status}", end="", flush=True)
                
                time.sleep(0.1)  # 100ms更新一次
                
            except KeyboardInterrupt:
                print("\n\n测试结束")
                break
                
        return True
        
    except Exception as e:
        print(f"❌ 交互式测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("🚀 开始WASD释放检测功能测试")
    print("测试时间:", time.strftime("%Y-%m-%d %H:%M:%S"))
    
    test_results = []
    
    # 1. 测试WASD静默期控制器
    result1 = test_wasd_silence_controller()
    test_results.append(("WASD静默期控制器", result1))
    
    # 2. 测试自动扳机系统集成
    result2 = test_auto_trigger_integration()
    test_results.append(("自动扳机系统集成", result2))
    
    # 3. 测试main_onnx集成
    result3 = test_main_onnx_integration()
    test_results.append(("main_onnx集成", result3))
    
    # 4. 交互式测试（可选）
    print("\n是否进行交互式测试？(y/n): ", end="")
    try:
        choice = input().lower().strip()
        if choice in ['y', 'yes', '是']:
            result4 = interactive_test()
            test_results.append(("交互式测试", result4))
    except:
        print("跳过交互式测试")
    
    # 汇总测试结果
    print("\n" + "=" * 60)
    print("📊 测试结果汇总")
    print("=" * 60)
    
    passed = 0
    total = len(test_results)
    
    for test_name, result in test_results:
        status = "✅ 通过" if result else "❌ 失败"
        print(f"{test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\n总体结果: {passed}/{total} 项测试通过")
    
    if passed == total:
        print("🎉 所有测试通过！WASD释放检测功能工作正常")
    else:
        print("⚠️ 部分测试失败，请检查相关功能")
    
    print("\n测试完成时间:", time.strftime("%Y-%m-%d %H:%M:%S"))

if __name__ == "__main__":
    main()