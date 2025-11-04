#!/usr/bin/env python3
"""
AI-Aimbot 完整 CUDA 功能测试
测试项目在 CUDA 模式下的完整功能
"""

import sys
import os
import numpy as np
import cv2
import torch
import onnxruntime as ort
import cupy as cp
from config import *
from utils.general import *

def test_cuda_onnx_inference():
    """测试 CUDA ONNX 推理完整流程"""
    print("=== CUDA ONNX 推理完整测试 ===")
    
    model_path = "yolov5s320Half.onnx"
    if not os.path.exists(model_path):
        print(f"✗ 模型文件不存在: {model_path}")
        return False
    
    try:
        # 使用 CUDA 提供者创建会话
        providers = ['CUDAExecutionProvider', 'CPUExecutionProvider']
        session = ort.InferenceSession(model_path, providers=providers)
        
        print(f"✓ 使用的执行提供者: {session.get_providers()}")
        
        # 获取输入信息
        input_info = session.get_inputs()[0]
        input_name = input_info.name
        input_shape = input_info.shape
        
        print(f"  模型输入: {input_name}, 形状: {input_shape}")
        
        # 创建测试图像数据
        test_image = np.random.randint(0, 255, (320, 320, 3), dtype=np.uint8)
        
        # 预处理图像（模拟实际使用场景）
        img_resized = torch.nn.functional.interpolate(
    torch.from_numpy(test_image).permute(2, 0, 1).float().unsqueeze(0).to('cuda'),
    size=(320, 320), mode='bilinear', align_corners=False
).squeeze(0).permute(1, 2, 0).cpu().numpy().astype(np.uint8)
        img_normalized = img_resized.astype(np.float16) / 255.0
        img_transposed = np.transpose(img_normalized, (2, 0, 1))  # HWC -> CHW
        img_batched = np.expand_dims(img_transposed, axis=0)  # 添加批次维度
        
        print(f"  预处理后形状: {img_batched.shape}")
        
        # 执行推理
        outputs = session.run(None, {input_name: img_batched})
        
        print(f"  推理输出形状: {[out.shape for out in outputs]}")
        print(f"  输出数据类型: {[out.dtype for out in outputs]}")
        
        # 验证输出
        if len(outputs) > 0 and outputs[0].shape[0] == 1:
            print("✓ CUDA ONNX 推理测试通过")
            return True
        else:
            print("✗ 推理输出格式异常")
            return False
            
    except Exception as e:
        print(f"✗ CUDA ONNX 推理测试失败: {e}")
        return False

def test_cupy_gpu_operations():
    """测试 CuPy GPU 操作"""
    print("\n=== CuPy GPU 操作测试 ===")
    
    try:
        # 创建 GPU 数组
        gpu_array = cp.random.randn(1000, 1000, dtype=cp.float32)
        
        # 执行矩阵运算
        result = cp.dot(gpu_array, gpu_array.T)
        
        # 同步并获取结果
        cp.cuda.Stream.null.synchronize()
        
        print(f"✓ GPU 矩阵运算完成，结果形状: {result.shape}")
        
        # 测试与 NumPy 的互操作
        cpu_result = cp.asnumpy(result[:10, :10])
        print(f"✓ GPU 到 CPU 数据传输测试通过")
        
        return True
        
    except Exception as e:
        print(f"✗ CuPy GPU 操作测试失败: {e}")
        return False

def test_pytorch_cuda_operations():
    """测试 PyTorch CUDA 操作"""
    print("\n=== PyTorch CUDA 操作测试 ===")
    
    try:
        # 创建 CUDA 张量
        device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        
        x = torch.randn(1000, 1000, device=device)
        y = torch.randn(1000, 1000, device=device)
        
        # 执行矩阵乘法
        result = torch.mm(x, y)
        
        # 同步 GPU
        torch.cuda.synchronize()
        
        print(f"✓ PyTorch CUDA 矩阵运算完成，结果形状: {result.shape}")
        print(f"✓ 使用设备: {result.device}")
        
        return True
        
    except Exception as e:
        print(f"✗ PyTorch CUDA 操作测试失败: {e}")
        return False

def test_memory_usage():
    """测试 GPU 内存使用情况"""
    print("\n=== GPU 内存使用测试 ===")
    
    try:
        if torch.cuda.is_available():
            # PyTorch GPU 内存
            torch.cuda.empty_cache()
            memory_allocated = torch.cuda.memory_allocated() / 1024**2  # MB
            memory_reserved = torch.cuda.memory_reserved() / 1024**2   # MB
            
            print(f"PyTorch GPU 内存:")
            print(f"  已分配: {memory_allocated:.2f} MB")
            print(f"  已保留: {memory_reserved:.2f} MB")
        
        # CuPy GPU 内存
        mempool = cp.get_default_memory_pool()
        used_bytes = mempool.used_bytes()
        total_bytes = mempool.total_bytes()
        
        print(f"CuPy GPU 内存:")
        print(f"  已使用: {used_bytes / 1024**2:.2f} MB")
        print(f"  总计: {total_bytes / 1024**2:.2f} MB")
        
        return True
        
    except Exception as e:
        print(f"✗ GPU 内存测试失败: {e}")
        return False

def test_project_integration():
    """测试项目集成"""
    print("\n=== 项目集成测试 ===")
    
    try:
        # 测试配置
        print(f"当前配置:")
        print(f"  onnxChoice: {onnxChoice} (3=NVIDIA)")
        print(f"  confidence: {confidence}")
        print(f"  screenShotWidth: {screenShotWidth}")
        print(f"  screenShotHeight: {screenShotHeight}")
        
        # 验证 ONNX 选择与 CUDA 的兼容性
        if onnxChoice == 3:  # NVIDIA
            print("✓ 配置为使用 NVIDIA CUDA 执行提供者")
        else:
            print(f"⚠ 当前配置 onnxChoice={onnxChoice}，不是 NVIDIA 模式")
        
        return True
        
    except Exception as e:
        print(f"✗ 项目集成测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("AI-Aimbot 完整 CUDA 功能测试")
    print("=" * 60)
    
    # 检查 CUDA 可用性
    if not torch.cuda.is_available():
        print("✗ CUDA 不可用，无法进行完整测试")
        return
    
    print(f"GPU 设备: {torch.cuda.get_device_name()}")
    print(f"CUDA 版本: {torch.version.cuda}")
    print(f"CuPy 版本: {cp.__version__}")
    print()
    
    # 运行所有测试
    tests = [
        test_cuda_onnx_inference,
        test_cupy_gpu_operations,
        test_pytorch_cuda_operations,
        test_memory_usage,
        test_project_integration
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print("\n" + "=" * 60)
    print(f"测试结果: {passed}/{total} 通过")
    
    if passed == total:
        print("🎉 所有 CUDA 功能测试通过！AI-Aimbot 项目已准备就绪！")
    else:
        print("⚠ 部分测试失败，请检查相关配置")

if __name__ == "__main__":
    main()