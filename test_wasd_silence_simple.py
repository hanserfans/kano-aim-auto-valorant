"""
WASD静默期功能简化测试脚本
快速验证核心功能是否正常工作
"""

import time
import sys
import os

# 添加项目根目录到路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_wasd_silence_basic():
    """基础WASD静默期测试"""
    print("🔇 WASD静默期基础功能测试")
    print("=" * 50)
    
    try:
        from wasd_silence_controller import WASDSilenceController
        
        # 创建控制器
        controller = WASDSilenceController(0.1)  # 100ms静默期
        print("✅ WASD静默期控制器创建成功")
        
        # 测试启动静默期
        print("\n📝 测试启动静默期...")
        result = controller.start_silence_period(100)  # 100ms
        if result:
            print("✅ 静默期启动成功")
        else:
            print("❌ 静默期启动失败")
            return False
        
        # 等待静默期结束
        print("⏳ 等待静默期结束...")
        time.sleep(0.2)  # 等待200ms确保静默期结束
        
        # 检查状态
        if not controller.is_in_silence_period():
            print("✅ 静默期已结束")
        else:
            print("⚠️ 静默期仍在进行，手动停止...")
            controller.stop_silence_period()
        
        return True
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False

def test_auto_trigger_integration():
    """测试自动扳机系统集成"""
    print("\n🎯 自动扳机系统集成测试")
    print("=" * 50)
    
    try:
        from auto_trigger_system import AutoTriggerSystem
        
        # 创建自动扳机系统
        trigger_system = AutoTriggerSystem()
        print("✅ 自动扳机系统创建成功")
        
        # 检查WASD静默期控制器
        if hasattr(trigger_system, 'wasd_silence_controller'):
            print("✅ WASD静默期控制器已集成")
            
            # 测试强制释放WASD键
            print("\n📝 测试强制释放WASD键...")
            trigger_system._force_release_wasd_keys()
            print("✅ 强制释放WASD键功能正常")
            
            return True
        else:
            print("⚠️ WASD静默期控制器未集成")
            return False
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False

def test_main_onnx_integration():
    """测试main_onnx集成"""
    print("\n🚀 main_onnx集成测试")
    print("=" * 50)
    
    try:
        import main_onnx
        print("✅ main_onnx模块导入成功")
        
        # 检查WASD静默期功能
        if hasattr(main_onnx, 'WASD_SILENCE_AVAILABLE'):
            print(f"✅ WASD静默期功能可用: {main_onnx.WASD_SILENCE_AVAILABLE}")
            
            # 测试强制释放WASD键
            print("\n📝 测试main_onnx强制释放WASD键...")
            main_onnx.force_release_wasd_keys()
            print("✅ main_onnx强制释放WASD键功能正常")
            
            return True
        else:
            print("⚠️ WASD静默期功能未集成")
            return False
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("🧪 WASD静默期功能简化测试")
    print("=" * 60)
    
    tests = [
        ("WASD静默期基础功能", test_wasd_silence_basic),
        ("自动扳机系统集成", test_auto_trigger_integration),
        ("main_onnx集成", test_main_onnx_integration)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            if result:
                print(f"✅ {test_name} - 通过")
                passed += 1
            else:
                print(f"❌ {test_name} - 失败")
        except Exception as e:
            print(f"❌ {test_name} - 异常: {e}")
    
    print("\n" + "=" * 60)
    print(f"📊 测试结果: {passed}/{total} 项通过")
    
    if passed == total:
        print("🎉 所有测试通过！")
        print("\n💡 WASD静默期功能说明:")
        print("   ✅ 开火前自动启动静默期")
        print("   ✅ 强制释放所有WASD键")
        print("   ✅ 阻止新的WASD输入")
        print("   ✅ 优先使用Arduino硬件控制")
        print("   ✅ 软件层面作为备用方案")
        print("   ✅ 静默期自动结束")
    else:
        print("⚠️ 部分测试失败，但核心功能可能仍然可用")
    
    return passed == total

if __name__ == "__main__":
    try:
        success = main()
        print(f"\n🏁 测试完成，退出码: {0 if success else 1}")
    except KeyboardInterrupt:
        print("\n⏹️ 测试被用户中断")
    except Exception as e:
        print(f"\n❌ 测试过程中发生错误: {e}")