#!/usr/bin/env python3
"""
AI-Aimbot 功能测试脚本
测试项目的核心组件是否正常工作
"""

import sys
import os
import numpy as np
import cv2
import torch
import onnxruntime as ort
from config import *
from utils.general import *

def test_pytorch_functionality():
    """测试 PyTorch 功能"""
    print("=== PyTorch 功能测试 ===")
    print(f"PyTorch 版本: {torch.__version__}")
    print(f"CUDA 可用: {torch.cuda.is_available()}")
    if torch.cuda.is_available():
        print(f"CUDA 版本: {torch.version.cuda}")
        print(f"GPU 数量: {torch.cuda.device_count()}")
        print(f"当前 GPU: {torch.cuda.get_device_name()}")
    
    # 测试基本张量操作
    x = torch.randn(1, 3, 320, 320)
    if torch.cuda.is_available():
        x_gpu = x.cuda()
        print("GPU 张量操作测试通过")
    print("PyTorch 功能测试完成\n")

def test_onnx_functionality():
    """测试 ONNX 功能"""
    print("=== ONNX 功能测试 ===")
    print(f"ONNX Runtime 版本: {ort.__version__}")
    print(f"可用提供者: {ort.get_available_providers()}")
    
    # 测试模型加载
    model_path = "yolov5s320Half.onnx"
    if os.path.exists(model_path):
        try:
            # 尝试使用 CPU 提供者
            session_cpu = ort.InferenceSession(model_path, providers=['CPUExecutionProvider'])
            print(f"✓ 模型加载成功 (CPU): {model_path}")
            
            # 获取输入信息
            input_info = session_cpu.get_inputs()[0]
            print(f"  输入形状: {input_info.shape}")
            print(f"  输入类型: {input_info.type}")
            
            # 测试推理
            input_data = np.random.randn(1, 3, 320, 320).astype(np.float16)
            outputs = session_cpu.run(None, {input_info.name: input_data})
            print(f"  推理输出形状: {[out.shape for out in outputs]}")
            print("✓ CPU 推理测试通过")
            
            # 尝试使用 CUDA 提供者（如果可用）
            if 'CUDAExecutionProvider' in ort.get_available_providers():
                try:
                    session_cuda = ort.InferenceSession(model_path, providers=['CUDAExecutionProvider'])
                    outputs_cuda = session_cuda.run(None, {input_info.name: input_data})
                    print("✓ CUDA 推理测试通过")
                except Exception as e:
                    print(f"⚠ CUDA 推理测试失败: {e}")
            
        except Exception as e:
            print(f"✗ 模型加载失败: {e}")
    else:
        print(f"✗ 模型文件不存在: {model_path}")
    
    print("ONNX 功能测试完成\n")

def test_opencv_functionality():
    """测试 OpenCV 功能"""
    print("=== OpenCV 功能测试 ===")
    print(f"OpenCV 版本: {cv2.__version__}")
    
    # 创建测试图像
    test_image = np.random.randint(0, 255, (320, 320, 3), dtype=np.uint8)
    
    # 测试基本图像操作
    gray = cv2.cvtColor(test_image, cv2.COLOR_BGR2GRAY)
    resized = torch.nn.functional.interpolate(
    torch.from_numpy(test_image).permute(2, 0, 1).float().unsqueeze(0).to('cuda'),
    size=(640, 640), mode='bilinear', align_corners=False
).squeeze(0).permute(1, 2, 0).cpu().numpy().astype(np.uint8)
    
    print("✓ 图像处理操作测试通过")
    print("OpenCV 功能测试完成\n")

def test_project_config():
    """测试项目配置"""
    print("=== 项目配置测试 ===")
    print(f"ONNX 选择: {onnxChoice}")
    print(f"置信度阈值: {confidence}")
    print(f"屏幕截图尺寸: {screenShotWidth}x{screenShotHeight}")
    print(f"使用遮罩: {useMask}")
    print(f"头部射击模式: {headshot_mode}")
    print("项目配置测试完成\n")

def test_cupy_availability():
    """测试 CuPy 可用性"""
    print("=== CuPy 可用性测试 ===")
    try:
        import cupy as cp
        print(f"✓ CuPy 可用，版本: {cp.__version__}")
        
        # 测试基本操作
        x = cp.array([1, 2, 3])
        y = cp.sum(x)
        print("✓ CuPy 基本操作测试通过")
        
    except ImportError:
        print("⚠ CuPy 不可用 (仍在安装中或安装失败)")
    except Exception as e:
        print(f"⚠ CuPy 测试失败: {e}")
    
    print("CuPy 测试完成\n")

def main():
    """主测试函数"""
    print("AI-Aimbot 项目功能测试")
    print("=" * 50)
    
    test_pytorch_functionality()
    test_onnx_functionality()
    test_opencv_functionality()
    test_project_config()
    test_cupy_availability()
    
    print("=" * 50)
    print("所有测试完成！")

if __name__ == "__main__":
    main()