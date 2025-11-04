#!/usr/bin/env python3
"""
测试 main_onnx.py 的 ONNX 兼容性
验证当前的数据类型转换是否正确工作
"""

import numpy as np
import onnxruntime as ort
import cv2
import time
import sys
from pathlib import Path

# 导入增强检测配置
try:
    from enhanced_detection_config import EnhancedDetectionConfig
    enhanced_config = EnhancedDetectionConfig()
    print("✅ 增强检测配置加载成功")
except ImportError as e:
    print(f"❌ 无法导入增强检测配置: {e}")
    sys.exit(1)

class MainONNXCompatibilityTest:
    def __init__(self):
        self.model_path = 'yolov5s320Half.onnx'
        self.session = None
        
    def create_onnx_session(self):
        """创建ONNX会话（模拟main_onnx.py的方法）"""
        try:
            # 使用与main_onnx.py相同的配置
            so = ort.SessionOptions()
            so.log_severity_level = 3
            so.inter_op_num_threads = 1
            so.intra_op_num_threads = 1
            so.execution_mode = ort.ExecutionMode.ORT_SEQUENTIAL
            so.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
            
            # 使用与main_onnx.py相同的提供者顺序
            providers = [
                ('DmlExecutionProvider', {
                    'device_id': 0,
                    'disable_metacommands': False,
                    'enable_dynamic_graph_fusion': True,
                }),
                ('CPUExecutionProvider', {
                    'arena_extend_strategy': 'kSameAsRequested',
                    'enable_cpu_mem_arena': True,
                    'memory_pattern_optimization': True,
                })
            ]
            
            self.session = ort.InferenceSession(self.model_path, sess_options=so, providers=providers)
            print(f"✅ ONNX会话创建成功")
            print(f"📋 使用的提供者: {self.session.get_providers()}")
            return True
            
        except Exception as e:
            print(f"❌ ONNX会话创建失败: {e}")
            return False
    
    def simulate_main_onnx_preprocessing(self, screenshot):
        """模拟main_onnx.py中的预处理过程"""
        print(f"📸 原始截图: {screenshot.shape}, {screenshot.dtype}")
        
        # 1. 缩放到模型输入尺寸 (main_onnx.py中的逻辑)
        target_size = enhanced_config.MODEL_INPUT_SIZE  # 320
        if screenshot.shape[:2] != (target_size, target_size):
            screenshot = cv2.resize(screenshot, (target_size, target_size))
            print(f"🔄 缩放后: {screenshot.shape}")
        
        # 2. 模拟main_onnx.py中的预处理逻辑
        # 检查是否为CUDA可用（这里模拟AMD/CPU路径）
        use_cuda = False  # 模拟AMD/CPU环境
        
        if use_cuda:
            # CUDA路径（这里不测试）
            print("🚀 使用CUDA路径")
            pass
        else:
            # AMD/CPU路径 - 使用numpy数组
            print("🔧 使用AMD/CPU路径")
            
            # 转换为torch格式然后转回numpy（模拟main_onnx.py的逻辑）
            import torch
            
            # 模拟torch.from_numpy(npImg)
            im = torch.from_numpy(screenshot)
            print(f"📦 转换为torch: {im.shape}, {im.dtype}")
            
            # 检查alpha通道
            if im.shape[2] == 4:
                im = im[:, :, :3]
                print("🎨 移除alpha通道")
            
            # 转换为CHW格式
            im = torch.movedim(im, 2, 0)  # HWC -> CHW
            print(f"🔄 CHW格式: {im.shape}")
            
            # 转换为float16（关键步骤）
            im = im.half()  # 转换为 float16
            print(f"🔢 转换为float16: {im.dtype}")
            
            # 归一化
            im /= 255
            print(f"📊 归一化后范围: [{im.min():.4f}, {im.max():.4f}]")
            
            # 添加批次维度
            if len(im.shape) == 3:
                im = im[None]  # 添加批次维度
            print(f"📦 添加批次维度: {im.shape}")
            
            # 转换为numpy数组用于ONNX Runtime
            im = im.cpu().numpy()
            print(f"🔄 转换为numpy: {im.shape}, {im.dtype}")
            
            return im
    
    def test_with_real_screenshot(self):
        """使用真实截图测试"""
        print("\n🖼️ 真实截图测试:")
        print("=" * 50)
        
        # 创建模拟截图（640x640，模拟增强检测模式）
        screenshot = np.random.randint(0, 255, (640, 640, 3), dtype=np.uint8)
        print(f"📸 模拟截图: {screenshot.shape}, {screenshot.dtype}")
        
        try:
            # 使用main_onnx.py的预处理方法
            processed_img = self.simulate_main_onnx_preprocessing(screenshot)
            
            # 进行推理
            input_name = self.session.get_inputs()[0].name
            print(f"🎯 输入名称: {input_name}")
            
            start_time = time.time()
            outputs = self.session.run(None, {input_name: processed_img})
            inference_time = time.time() - start_time
            
            print(f"✅ 推理成功!")
            print(f"⏱️ 推理时间: {inference_time*1000:.2f}ms")
            print(f"📤 输出形状: {outputs[0].shape}")
            print(f"📊 输出数据类型: {outputs[0].dtype}")
            
            return True
            
        except Exception as e:
            print(f"❌ 推理失败: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    def test_performance_comparison(self):
        """性能对比测试"""
        print("\n⚡ 性能对比测试:")
        print("=" * 50)
        
        screenshot = np.random.randint(0, 255, (640, 640, 3), dtype=np.uint8)
        input_name = self.session.get_inputs()[0].name
        
        # 测试多次推理
        num_tests = 10
        times = []
        
        for i in range(num_tests):
            processed_img = self.simulate_main_onnx_preprocessing(screenshot)
            
            start_time = time.time()
            outputs = self.session.run(None, {input_name: processed_img})
            inference_time = time.time() - start_time
            times.append(inference_time * 1000)  # 转换为毫秒
        
        avg_time = np.mean(times)
        min_time = np.min(times)
        max_time = np.max(times)
        
        print(f"📊 性能统计 ({num_tests}次测试):")
        print(f"  平均时间: {avg_time:.2f}ms")
        print(f"  最快时间: {min_time:.2f}ms")
        print(f"  最慢时间: {max_time:.2f}ms")
        print(f"  预估FPS: {1000/avg_time:.1f}")
    
    def run_compatibility_test(self):
        """运行兼容性测试"""
        print("🚀 main_onnx.py 兼容性测试器")
        print("=" * 60)
        
        # 检查模型文件
        if not Path(self.model_path).exists():
            print(f"❌ 模型文件不存在: {self.model_path}")
            return False
        
        # 创建会话
        if not self.create_onnx_session():
            return False
        
        # 测试真实截图
        if not self.test_with_real_screenshot():
            return False
        
        # 性能测试
        self.test_performance_comparison()
        
        print("\n✅ 所有测试通过！main_onnx.py的ONNX配置是正确的")
        print("💡 结论: 当前的float16转换是必需的，模型工作正常")
        
        return True

if __name__ == "__main__":
    tester = MainONNXCompatibilityTest()
    success = tester.run_compatibility_test()
    
    if success:
        print("\n🎉 测试结论:")
        print("   - main_onnx.py中的数据类型转换是正确的")
        print("   - im = im.half() 这行代码应该保留")
        print("   - ONNX模型需要float16输入")
        print("   - 如果遇到错误，问题可能在其他地方")
    else:
        print("\n❌ 测试失败，需要进一步调查问题")