#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
增强多线程处理器Float16修复验证测试
验证修复后的数据类型转换是否正确工作
"""

import numpy as np
import time
import sys
import os

# 导入相关模块
try:
    from enhanced_multi_threaded_processor import EnhancedMultiThreadedAIProcessor
    ENHANCED_AVAILABLE = True
except ImportError as e:
    print(f"[ERROR] 增强多线程处理器不可用: {e}")
    ENHANCED_AVAILABLE = False

try:
    from high_performance_screenshot_system import HighPerformanceScreenshotSystem
    SCREENSHOT_AVAILABLE = True
except ImportError as e:
    print(f"[ERROR] 高性能截图系统不可用: {e}")
    SCREENSHOT_AVAILABLE = False

class EnhancedMultiThreadedFixTester:
    """增强多线程处理器修复测试器"""
    
    def __init__(self):
        self.test_results = {}
        
    def test_datatype_conversion_fix(self):
        """测试数据类型转换修复"""
        print("\n🔧 测试数据类型转换修复")
        print("=" * 60)
        
        if not ENHANCED_AVAILABLE:
            print("❌ 增强多线程处理器不可用")
            return
        
        try:
            # 创建增强多线程处理器
            processor = EnhancedMultiThreadedAIProcessor(
                model_path="yolov5s320Half.onnx",
                num_inference_threads=1,
                num_postprocess_threads=1,
                batch_size=1,
                enable_gpu_inference=True,
                max_frame_age=0.05
            )
            
            print(f"✅ 增强多线程处理器创建成功")
            
            # 测试不同数据类型的输入
            test_cases = [
                ("uint8图像", np.random.randint(0, 255, (320, 320, 3), dtype=np.uint8)),
                ("float32图像", np.random.rand(320, 320, 3).astype(np.float32)),
                ("float64图像", np.random.rand(320, 320, 3).astype(np.float64)),
            ]
            
            for test_name, test_image in test_cases:
                print(f"\n📊 测试 {test_name}")
                print(f"   • 输入形状: {test_image.shape}")
                print(f"   • 输入数据类型: {test_image.dtype}")
                
                try:
                    # 测试数据预处理
                    processed_input = processor._prepare_model_input(test_image)
                    
                    print(f"   • 处理后形状: {processed_input.shape}")
                    print(f"   • 处理后数据类型: {processed_input.dtype}")
                    print(f"   • 数值范围: [{processed_input.min():.4f}, {processed_input.max():.4f}]")
                    
                    # 验证数据类型是否为float16
                    if processed_input.dtype == np.float16:
                        print(f"   ✅ 数据类型转换正确 (float16)")
                        self.test_results[f"datatype_{test_name}"] = {
                            'status': 'success',
                            'input_dtype': str(test_image.dtype),
                            'output_dtype': str(processed_input.dtype),
                            'shape_correct': processed_input.ndim == 4,
                            'value_range': [float(processed_input.min()), float(processed_input.max())]
                        }
                    else:
                        print(f"   ❌ 数据类型转换失败，期望float16，得到{processed_input.dtype}")
                        self.test_results[f"datatype_{test_name}"] = {
                            'status': 'failed',
                            'error': f'Wrong dtype: {processed_input.dtype}'
                        }
                        
                except Exception as e:
                    print(f"   ❌ 处理失败: {e}")
                    self.test_results[f"datatype_{test_name}"] = {
                        'status': 'failed',
                        'error': str(e)
                    }
            
        except Exception as e:
            print(f"❌ 测试失败: {e}")
            self.test_results['processor_creation'] = {
                'status': 'failed',
                'error': str(e)
            }
    
    def test_onnx_inference_compatibility(self):
        """测试ONNX推理兼容性"""
        print("\n🎯 测试ONNX推理兼容性")
        print("=" * 60)
        
        if not ENHANCED_AVAILABLE:
            print("❌ 增强多线程处理器不可用")
            return
        
        try:
            # 创建处理器并启动
            processor = EnhancedMultiThreadedAIProcessor(
                model_path="yolov5s320Half.onnx",
                num_inference_threads=1,
                num_postprocess_threads=1,
                batch_size=1,
                enable_gpu_inference=True,
                max_frame_age=0.05
            )
            
            processor.start()
            print(f"✅ 增强多线程处理器已启动")
            
            # 创建测试图像
            test_image = np.random.randint(0, 255, (320, 320, 3), dtype=np.uint8)
            
            print(f"\n📸 提交推理任务")
            print(f"   • 图像形状: {test_image.shape}")
            print(f"   • 图像数据类型: {test_image.dtype}")
            
            # 提交推理任务
            success = processor.process_frame_async(test_image, metadata={'frame_id': 1})
            
            if success:
                print(f"   ✅ 任务提交成功")
                
                # 等待结果
                print(f"   ⏳ 等待推理结果...")
                start_time = time.time()
                timeout = 5.0  # 5秒超时
                
                result = None
                while time.time() - start_time < timeout:
                    result = processor.get_result()
                    if result is not None:
                        break
                    time.sleep(0.01)
                
                if result is not None:
                    print(f"   ✅ 推理成功完成")
                    print(f"   • 结果类型: {type(result)}")
                    print(f"   • 推理时间: {time.time() - start_time:.3f}s")
                    
                    self.test_results['onnx_inference'] = {
                        'status': 'success',
                        'inference_time': time.time() - start_time,
                        'result_type': str(type(result))
                    }
                else:
                    print(f"   ⚠️ 推理超时 (>{timeout}s)")
                    self.test_results['onnx_inference'] = {
                        'status': 'timeout',
                        'timeout': timeout
                    }
            else:
                print(f"   ❌ 任务提交失败")
                self.test_results['onnx_inference'] = {
                    'status': 'failed',
                    'error': 'Task submission failed'
                }
            
            # 停止处理器
            processor.stop()
            print(f"   🛑 处理器已停止")
            
        except Exception as e:
            print(f"❌ ONNX推理测试失败: {e}")
            self.test_results['onnx_inference'] = {
                'status': 'failed',
                'error': str(e)
            }
    
    def test_integration_with_screenshot_system(self):
        """测试与截图系统的集成"""
        print("\n🖼️ 测试与截图系统的集成")
        print("=" * 60)
        
        if not ENHANCED_AVAILABLE or not SCREENSHOT_AVAILABLE:
            print("❌ 所需组件不可用")
            return
        
        try:
            # 创建截图系统
            screenshot_system = HighPerformanceScreenshotSystem(
                target_fps=60,
                num_capture_threads=1,
                num_processing_threads=1,
                capture_method="mss"
            )
            
            # 创建AI处理器
            ai_processor = EnhancedMultiThreadedAIProcessor(
                model_path="yolov5s320Half.onnx",
                num_inference_threads=1,
                num_postprocess_threads=1,
                batch_size=1,
                enable_gpu_inference=True,
                max_frame_age=0.05
            )
            
            ai_processor.start()
            
            print(f"✅ 系统集成测试准备完成")
            
            # 模拟截图数据
            mock_screenshot = np.random.randint(0, 255, (640, 640, 3), dtype=np.uint8)
            
            # 缩放到模型输入尺寸
            import cv2
            resized_frame = cv2.resize(mock_screenshot, (320, 320))
            
            print(f"📸 处理模拟截图")
            print(f"   • 原始尺寸: {mock_screenshot.shape}")
            print(f"   • 缩放后尺寸: {resized_frame.shape}")
            
            # 提交到AI处理器
            success = ai_processor.process_frame_async(resized_frame, metadata={'frame_id': 1})
            
            if success:
                print(f"   ✅ 集成测试成功")
                self.test_results['integration_test'] = {
                    'status': 'success',
                    'screenshot_shape': mock_screenshot.shape,
                    'processed_shape': resized_frame.shape
                }
            else:
                print(f"   ❌ 集成测试失败")
                self.test_results['integration_test'] = {
                    'status': 'failed',
                    'error': 'Frame submission failed'
                }
            
            ai_processor.stop()
            
        except Exception as e:
            print(f"❌ 集成测试失败: {e}")
            self.test_results['integration_test'] = {
                'status': 'failed',
                'error': str(e)
            }
    
    def print_summary(self):
        """打印测试总结"""
        print("\n" + "=" * 80)
        print("🎯 增强多线程处理器修复验证总结")
        print("=" * 80)
        
        # 数据类型转换测试
        print("\n🔧 数据类型转换测试:")
        datatype_tests = {k: v for k, v in self.test_results.items() if k.startswith('datatype_')}
        for test_name, result in datatype_tests.items():
            if result['status'] == 'success':
                print(f"   ✅ {test_name}: {result['input_dtype']} -> {result['output_dtype']}")
            else:
                print(f"   ❌ {test_name}: {result.get('error', 'Unknown error')}")
        
        # ONNX推理测试
        print(f"\n🎯 ONNX推理测试:")
        if 'onnx_inference' in self.test_results:
            result = self.test_results['onnx_inference']
            if result['status'] == 'success':
                print(f"   ✅ 推理成功 (耗时: {result['inference_time']:.3f}s)")
            elif result['status'] == 'timeout':
                print(f"   ⚠️ 推理超时 (>{result['timeout']}s)")
            else:
                print(f"   ❌ 推理失败: {result.get('error', 'Unknown error')}")
        
        # 集成测试
        print(f"\n🖼️ 系统集成测试:")
        if 'integration_test' in self.test_results:
            result = self.test_results['integration_test']
            if result['status'] == 'success':
                print(f"   ✅ 集成测试成功")
            else:
                print(f"   ❌ 集成测试失败: {result.get('error', 'Unknown error')}")
        
        # 总结
        print(f"\n💡 修复效果总结:")
        success_count = sum(1 for r in self.test_results.values() if r.get('status') == 'success')
        total_count = len(self.test_results)
        
        if success_count == total_count:
            print(f"   🎉 所有测试通过 ({success_count}/{total_count})")
            print(f"   ✅ Float16数据类型转换修复成功")
            print(f"   ✅ ONNX推理兼容性恢复正常")
            print(f"   ✅ 多线程系统可以正常使用")
        else:
            print(f"   ⚠️ 部分测试失败 ({success_count}/{total_count})")
            print(f"   🔧 可能需要进一步调试")

def main():
    """主函数"""
    print("🚀 增强多线程处理器Float16修复验证测试")
    print("=" * 80)
    
    tester = EnhancedMultiThreadedFixTester()
    
    # 运行所有测试
    tester.test_datatype_conversion_fix()
    tester.test_onnx_inference_compatibility()
    tester.test_integration_with_screenshot_system()
    
    # 打印总结
    tester.print_summary()
    
    print(f"\n🎉 测试完成！")

if __name__ == "__main__":
    main()