#!/usr/bin/env python3
"""
ONNX 数据类型测试和修复脚本
检查ONNX模型的输入数据类型要求，并测试不同数据类型的兼容性
"""

import numpy as np
import onnxruntime as ort
import cv2
import time
from pathlib import Path

class ONNXDataTypeTest:
    def __init__(self):
        self.model_path = 'yolov5s320Half.onnx'
        self.session = None
        
    def check_model_exists(self):
        """检查模型文件是否存在"""
        if not Path(self.model_path).exists():
            print(f"❌ 模型文件不存在: {self.model_path}")
            return False
        print(f"✅ 模型文件存在: {self.model_path}")
        return True
    
    def create_onnx_session(self):
        """创建ONNX会话"""
        try:
            # 配置会话选项
            so = ort.SessionOptions()
            so.log_severity_level = 3  # 减少日志输出
            
            # 优先使用GPU提供者
            providers = [
                ('DmlExecutionProvider', {}),  # DirectML (AMD/Intel GPU)
                ('CUDAExecutionProvider', {}),  # NVIDIA GPU
                ('CPUExecutionProvider', {})    # CPU fallback
            ]
            
            self.session = ort.InferenceSession(self.model_path, sess_options=so, providers=providers)
            print(f"✅ ONNX会话创建成功")
            print(f"📋 使用的提供者: {self.session.get_providers()}")
            return True
            
        except Exception as e:
            print(f"❌ ONNX会话创建失败: {e}")
            return False
    
    def check_model_inputs(self):
        """检查模型输入要求"""
        if not self.session:
            print("❌ 会话未初始化")
            return
            
        print("\n🔍 模型输入信息:")
        print("=" * 50)
        
        inputs = self.session.get_inputs()
        for i, input_info in enumerate(inputs):
            print(f"输入 {i}:")
            print(f"  名称: {input_info.name}")
            print(f"  形状: {input_info.shape}")
            print(f"  数据类型: {input_info.type}")
            
        outputs = self.session.get_outputs()
        print(f"\n📤 模型输出信息:")
        for i, output_info in enumerate(outputs):
            print(f"输出 {i}:")
            print(f"  名称: {output_info.name}")
            print(f"  形状: {output_info.shape}")
            print(f"  数据类型: {output_info.type}")
    
    def create_test_image(self, dtype=np.float32):
        """创建测试图像"""
        # 创建320x320的随机图像
        img = np.random.randint(0, 255, (320, 320, 3), dtype=np.uint8)
        
        # 转换为CHW格式并归一化
        img = img.transpose(2, 0, 1)  # HWC -> CHW
        img = img.astype(dtype) / 255.0
        
        # 添加批次维度
        img = img[np.newaxis, ...]  # (1, 3, 320, 320)
        
        return img
    
    def test_datatype_compatibility(self):
        """测试不同数据类型的兼容性"""
        if not self.session:
            print("❌ 会话未初始化")
            return
            
        print("\n🧪 数据类型兼容性测试:")
        print("=" * 50)
        
        # 获取输入名称
        input_name = self.session.get_inputs()[0].name
        
        # 测试不同的数据类型
        test_types = [
            (np.float32, "float32"),
            (np.float16, "float16"),
            (np.uint8, "uint8")
        ]
        
        results = {}
        
        for dtype, dtype_name in test_types:
            print(f"\n📊 测试 {dtype_name}:")
            try:
                # 创建测试图像
                test_img = self.create_test_image(dtype)
                print(f"  输入形状: {test_img.shape}")
                print(f"  输入数据类型: {test_img.dtype}")
                print(f"  数据范围: [{test_img.min():.4f}, {test_img.max():.4f}]")
                
                # 进行推理
                start_time = time.time()
                outputs = self.session.run(None, {input_name: test_img})
                inference_time = time.time() - start_time
                
                print(f"  ✅ 推理成功")
                print(f"  ⏱️ 推理时间: {inference_time*1000:.2f}ms")
                print(f"  📤 输出形状: {outputs[0].shape}")
                
                results[dtype_name] = {
                    'success': True,
                    'inference_time': inference_time,
                    'output_shape': outputs[0].shape
                }
                
            except Exception as e:
                print(f"  ❌ 推理失败: {e}")
                results[dtype_name] = {
                    'success': False,
                    'error': str(e)
                }
        
        return results
    
    def test_preprocessing_pipeline(self):
        """测试完整的预处理管道"""
        print("\n🔄 预处理管道测试:")
        print("=" * 50)
        
        # 模拟真实的截图数据 (640x640 BGR)
        screenshot = np.random.randint(0, 255, (640, 640, 3), dtype=np.uint8)
        print(f"原始截图: {screenshot.shape}, {screenshot.dtype}")
        
        # 测试不同的预处理方法
        methods = {
            'float32_method': self._preprocess_float32,
            'float16_method': self._preprocess_float16,
            'optimized_method': self._preprocess_optimized
        }
        
        for method_name, method_func in methods.items():
            print(f"\n📋 测试 {method_name}:")
            try:
                processed_img = method_func(screenshot)
                print(f"  处理后形状: {processed_img.shape}")
                print(f"  处理后数据类型: {processed_img.dtype}")
                print(f"  数据范围: [{processed_img.min():.4f}, {processed_img.max():.4f}]")
                
                # 测试推理
                input_name = self.session.get_inputs()[0].name
                start_time = time.time()
                outputs = self.session.run(None, {input_name: processed_img})
                inference_time = time.time() - start_time
                
                print(f"  ✅ 推理成功，耗时: {inference_time*1000:.2f}ms")
                
            except Exception as e:
                print(f"  ❌ 失败: {e}")
    
    def _preprocess_float32(self, img):
        """float32预处理方法"""
        # 缩放到320x320
        img = cv2.resize(img, (320, 320))
        # 转换为CHW格式
        img = img.transpose(2, 0, 1)
        # 转换为float32并归一化
        img = img.astype(np.float32) / 255.0
        # 添加批次维度
        return img[np.newaxis, ...]
    
    def _preprocess_float16(self, img):
        """float16预处理方法（当前main_onnx.py使用的方法）"""
        # 缩放到320x320
        img = cv2.resize(img, (320, 320))
        # 转换为CHW格式
        img = img.transpose(2, 0, 1)
        # 转换为float16并归一化
        img = img.astype(np.float16) / 255.0
        # 添加批次维度
        return img[np.newaxis, ...]
    
    def _preprocess_optimized(self, img):
        """优化的预处理方法"""
        # 缩放到320x320
        img = cv2.resize(img, (320, 320))
        # 转换为CHW格式
        img = img.transpose(2, 0, 1)
        # 先归一化再转换数据类型（避免精度损失）
        img = img.astype(np.float32) / 255.0
        # 根据模型要求选择数据类型
        model_input_type = self.session.get_inputs()[0].type
        if 'float16' in model_input_type:
            img = img.astype(np.float16)
        # 添加批次维度
        return img[np.newaxis, ...]
    
    def generate_fix_recommendations(self, test_results):
        """生成修复建议"""
        print("\n💡 修复建议:")
        print("=" * 50)
        
        # 分析测试结果
        successful_types = [dtype for dtype, result in test_results.items() if result['success']]
        failed_types = [dtype for dtype, result in test_results.items() if not result['success']]
        
        if 'float32' in successful_types:
            print("✅ 推荐使用 float32 数据类型")
            print("   - 兼容性最好")
            print("   - 精度最高")
            print("   - 大多数ONNX模型的标准输入类型")
            
        if 'float16' in failed_types:
            print("⚠️ float16 存在问题")
            print("   - 可能导致精度损失")
            print("   - 某些ONNX Runtime版本不完全支持")
            print("   - 建议改用float32")
            
        print("\n🔧 代码修复建议:")
        print("在 main_onnx.py 中，将:")
        print("   im = im.half()  # 转换为 float16")
        print("改为:")
        print("   # im = im.half()  # 注释掉float16转换")
        print("   # 保持float32以确保兼容性")
    
    def run_all_tests(self):
        """运行所有测试"""
        print("🚀 ONNX 数据类型测试器")
        print("=" * 60)
        
        # 检查模型文件
        if not self.check_model_exists():
            return
        
        # 创建会话
        if not self.create_onnx_session():
            return
        
        # 检查模型输入
        self.check_model_inputs()
        
        # 测试数据类型兼容性
        test_results = self.test_datatype_compatibility()
        
        # 测试预处理管道
        self.test_preprocessing_pipeline()
        
        # 生成修复建议
        self.generate_fix_recommendations(test_results)
        
        print("\n✅ 测试完成")

if __name__ == "__main__":
    tester = ONNXDataTypeTest()
    tester.run_all_tests()