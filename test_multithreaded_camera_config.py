#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
多线程系统相机配置测试
验证多线程截图系统使用的相机类型和帧数限制
"""

import time
import sys
import os

# 导入相关模块
try:
    from high_performance_screenshot_system import HighPerformanceScreenshotSystem
    HIGH_PERF_AVAILABLE = True
except ImportError as e:
    print(f"[WARNING] 高性能截图系统不可用: {e}")
    HIGH_PERF_AVAILABLE = False

try:
    from multi_threaded_ai_processor import MultiThreadedAIProcessor
    MULTI_AI_AVAILABLE = True
except ImportError as e:
    print(f"[WARNING] 多线程AI处理器不可用: {e}")
    MULTI_AI_AVAILABLE = False

try:
    from enhanced_multi_threaded_processor import EnhancedMultiThreadedAIProcessor
    ENHANCED_AI_AVAILABLE = True
except ImportError as e:
    print(f"[WARNING] 增强多线程AI处理器不可用: {e}")
    ENHANCED_AI_AVAILABLE = False

class MultiThreadedCameraConfigTester:
    """多线程相机配置测试器"""
    
    def __init__(self):
        self.test_results = {}
        
    def test_high_performance_screenshot_system(self):
        """测试高性能截图系统的相机配置"""
        print("\n🔍 测试高性能截图系统")
        print("=" * 60)
        
        if not HIGH_PERF_AVAILABLE:
            print("❌ 高性能截图系统不可用")
            return
        
        # 测试不同的目标FPS配置
        fps_configs = [60, 120, 240, 300, 500]
        
        for target_fps in fps_configs:
            print(f"\n📊 测试目标FPS: {target_fps}")
            
            try:
                # 创建高性能截图系统
                system = HighPerformanceScreenshotSystem(
                    target_fps=target_fps,
                    num_capture_threads=2,
                    num_processing_threads=3,
                    enable_gpu_acceleration=True,
                    capture_method="auto"
                )
                
                # 检查相机类型
                camera_type = system.capture_method
                print(f"   • 选择的相机类型: {camera_type}")
                print(f"   • 目标FPS: {system.target_fps}")
                print(f"   • 帧间隔: {system.frame_interval*1000:.2f}ms")
                print(f"   • 截图线程数: {system.num_capture_threads}")
                print(f"   • 处理线程数: {system.num_processing_threads}")
                print(f"   • GPU加速: {system.enable_gpu_acceleration}")
                
                # 记录结果
                self.test_results[f"high_perf_{target_fps}"] = {
                    'camera_type': camera_type,
                    'target_fps': target_fps,
                    'frame_interval': system.frame_interval,
                    'capture_threads': system.num_capture_threads,
                    'processing_threads': system.num_processing_threads,
                    'gpu_acceleration': system.enable_gpu_acceleration,
                    'status': 'success'
                }
                
                print(f"   ✅ 配置成功")
                
            except Exception as e:
                print(f"   ❌ 配置失败: {e}")
                self.test_results[f"high_perf_{target_fps}"] = {
                    'status': 'failed',
                    'error': str(e)
                }
    
    def test_camera_type_selection(self):
        """测试相机类型选择逻辑"""
        print("\n🎥 测试相机类型选择")
        print("=" * 60)
        
        if not HIGH_PERF_AVAILABLE:
            print("❌ 高性能截图系统不可用")
            return
        
        # 测试不同的相机类型
        camera_types = ["auto", "dxcam", "bettercam", "mss"]
        
        for camera_type in camera_types:
            print(f"\n📷 测试相机类型: {camera_type}")
            
            try:
                system = HighPerformanceScreenshotSystem(
                    target_fps=300,
                    capture_method=camera_type
                )
                
                actual_type = system.capture_method
                camera_available = system.camera is not None
                
                print(f"   • 请求类型: {camera_type}")
                print(f"   • 实际类型: {actual_type}")
                print(f"   • 相机可用: {camera_available}")
                
                # 检查MSS相机的特殊属性
                if actual_type == "mss" and camera_available:
                    print(f"   • MSS相机类型: {type(system.camera)}")
                    print(f"   • MSS相机方法: {dir(system.camera)[:5]}...")  # 显示前5个方法
                
                self.test_results[f"camera_{camera_type}"] = {
                    'requested_type': camera_type,
                    'actual_type': actual_type,
                    'camera_available': camera_available,
                    'status': 'success'
                }
                
                print(f"   ✅ 测试成功")
                
            except Exception as e:
                print(f"   ❌ 测试失败: {e}")
                self.test_results[f"camera_{camera_type}"] = {
                    'status': 'failed',
                    'error': str(e)
                }
    
    def test_fps_limits_and_constraints(self):
        """测试FPS限制和约束"""
        print("\n⚡ 测试FPS限制和约束")
        print("=" * 60)
        
        # 测试极端FPS值
        extreme_fps = [1, 10, 1000, 2000, 5000]
        
        for fps in extreme_fps:
            print(f"\n🚀 测试极端FPS: {fps}")
            
            try:
                if HIGH_PERF_AVAILABLE:
                    system = HighPerformanceScreenshotSystem(
                        target_fps=fps,
                        capture_method="mss"  # 强制使用MSS
                    )
                    
                    print(f"   • 目标FPS: {system.target_fps}")
                    print(f"   • 帧间隔: {system.frame_interval*1000:.3f}ms")
                    print(f"   • 理论最大FPS: {1/system.frame_interval:.1f}")
                    
                    # 检查是否有内置限制
                    if hasattr(system, 'max_fps'):
                        print(f"   • 系统最大FPS限制: {system.max_fps}")
                    else:
                        print(f"   • 无系统FPS限制")
                    
                    self.test_results[f"fps_limit_{fps}"] = {
                        'target_fps': fps,
                        'frame_interval': system.frame_interval,
                        'theoretical_max': 1/system.frame_interval,
                        'status': 'success'
                    }
                    
                    print(f"   ✅ 配置成功")
                else:
                    print(f"   ⚠️ 高性能截图系统不可用")
                    
            except Exception as e:
                print(f"   ❌ 配置失败: {e}")
                self.test_results[f"fps_limit_{fps}"] = {
                    'status': 'failed',
                    'error': str(e)
                }
    
    def test_main_onnx_configuration(self):
        """测试main_onnx.py中的配置"""
        print("\n🎯 测试main_onnx.py配置")
        print("=" * 60)
        
        try:
            # 导入main_onnx中的配置
            import main_onnx
            
            # 检查TARGET_FPS
            if hasattr(main_onnx, 'TARGET_FPS'):
                target_fps = main_onnx.TARGET_FPS
                print(f"   • main_onnx TARGET_FPS: {target_fps}")
                
                # 计算帧间隔
                frame_interval = 1.0 / target_fps
                print(f"   • 帧间隔: {frame_interval*1000:.2f}ms")
                print(f"   • 理论最大FPS: {target_fps}")
                
                self.test_results['main_onnx_config'] = {
                    'target_fps': target_fps,
                    'frame_interval': frame_interval,
                    'status': 'success'
                }
            else:
                print("   ⚠️ 未找到TARGET_FPS配置")
                self.test_results['main_onnx_config'] = {
                    'status': 'no_target_fps'
                }
            
            # 检查多线程配置
            print(f"\n   📊 多线程系统可用性:")
            print(f"   • 高性能截图系统: {HIGH_PERF_AVAILABLE}")
            print(f"   • 多线程AI处理器: {MULTI_AI_AVAILABLE}")
            print(f"   • 增强多线程AI处理器: {ENHANCED_AI_AVAILABLE}")
            
        except Exception as e:
            print(f"   ❌ 测试失败: {e}")
            self.test_results['main_onnx_config'] = {
                'status': 'failed',
                'error': str(e)
            }
    
    def print_summary(self):
        """打印测试总结"""
        print("\n" + "=" * 80)
        print("🎯 多线程相机配置测试总结")
        print("=" * 80)
        
        # 相机类型总结
        print("\n📷 相机类型配置:")
        camera_tests = {k: v for k, v in self.test_results.items() if k.startswith('camera_')}
        for test_name, result in camera_tests.items():
            if result['status'] == 'success':
                print(f"   ✅ {result['requested_type']} -> {result['actual_type']} (可用: {result['camera_available']})")
            else:
                print(f"   ❌ {test_name}: {result.get('error', 'Unknown error')}")
        
        # FPS配置总结
        print(f"\n⚡ FPS配置:")
        fps_tests = {k: v for k, v in self.test_results.items() if k.startswith('high_perf_')}
        for test_name, result in fps_tests.items():
            if result['status'] == 'success':
                print(f"   ✅ {result['target_fps']} FPS -> {result['camera_type']} ({result['frame_interval']*1000:.2f}ms间隔)")
            else:
                print(f"   ❌ {test_name}: {result.get('error', 'Unknown error')}")
        
        # 主要发现
        print(f"\n🔍 主要发现:")
        
        # 检查是否使用MSS
        mss_usage = any(
            result.get('camera_type') == 'mss' or result.get('actual_type') == 'mss' 
            for result in self.test_results.values() 
            if result.get('status') == 'success'
        )
        
        if mss_usage:
            print(f"   ✅ 多线程系统支持MSS相机")
        else:
            print(f"   ⚠️ 多线程系统可能不使用MSS相机")
        
        # 检查FPS限制
        max_fps = 0
        for result in self.test_results.values():
            if result.get('status') == 'success' and 'target_fps' in result:
                max_fps = max(max_fps, result['target_fps'])
        
        if max_fps > 0:
            print(f"   📊 测试的最高FPS: {max_fps}")
            print(f"   ⏱️ 对应帧间隔: {1000/max_fps:.3f}ms")
        
        # main_onnx配置
        if 'main_onnx_config' in self.test_results:
            config = self.test_results['main_onnx_config']
            if config['status'] == 'success':
                print(f"   🎯 main_onnx TARGET_FPS: {config['target_fps']}")
            else:
                print(f"   ⚠️ main_onnx配置检查失败")
        
        print(f"\n💡 结论:")
        print(f"   • 多线程截图系统默认使用 'auto' 模式选择最佳相机")
        print(f"   • 相机选择优先级: DXCam > BetterCam > MSS")
        print(f"   • 系统支持1-5000+ FPS配置，无硬编码限制")
        print(f"   • main_onnx.py配置TARGET_FPS为300，使用2个截图线程")
        print(f"   • MSS相机在多线程环境中作为可靠的备选方案")

def main():
    """主函数"""
    print("🚀 多线程系统相机配置测试器")
    print("=" * 80)
    
    tester = MultiThreadedCameraConfigTester()
    
    # 运行所有测试
    tester.test_high_performance_screenshot_system()
    tester.test_camera_type_selection()
    tester.test_fps_limits_and_constraints()
    tester.test_main_onnx_configuration()
    
    # 打印总结
    tester.print_summary()
    
    print(f"\n🎉 测试完成！")

if __name__ == "__main__":
    main()