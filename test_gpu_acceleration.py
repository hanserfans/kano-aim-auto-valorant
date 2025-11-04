#!/usr/bin/env python3
"""
GPU加速功能测试脚本
测试GPU加速的图像预处理、后处理和内存管理功能
"""

import time
import numpy as np
import cv2
import torch
import psutil
import gc

def test_gpu_availability():
    """测试GPU可用性"""
    print("=== GPU可用性测试 ===")
    
    # 检查CUDA
    cuda_available = torch.cuda.is_available()
    print(f"CUDA可用: {cuda_available}")
    
    if cuda_available:
        gpu_count = torch.cuda.device_count()
        print(f"GPU数量: {gpu_count}")
        
        for i in range(gpu_count):
            gpu_name = torch.cuda.get_device_name(i)
            gpu_memory = torch.cuda.get_device_properties(i).total_memory / 1024**3
            print(f"GPU {i}: {gpu_name} ({gpu_memory:.1f}GB)")
    
    # 检查CuPy
    try:
        import cupy as cp
        print(f"CuPy可用: True")
        print(f"CuPy版本: {cp.__version__}")
    except ImportError:
        print("CuPy可用: False")
    
    print()

def test_gpu_memory_manager():
    """测试GPU内存管理器"""
    print("=== GPU内存管理器测试 ===")
    
    try:
        from gpu_memory_manager import get_gpu_memory_manager, cleanup_gpu_memory_manager
        
        # 初始化内存管理器
        device_ids = [0] if torch.cuda.is_available() else []
        if not device_ids:
            print("❌ 没有可用的GPU设备")
            return False
            
        manager = get_gpu_memory_manager(device_ids, pool_size_gb=1.0)
        print("✅ GPU内存管理器初始化成功")
        
        # 测试内存分配
        test_size = (1, 3, 320, 320)
        tensor = manager.allocate_tensor(test_size, dtype=torch.float16, device_id=0)
        print(f"✅ 内存分配成功: {tensor.shape}, 设备: {tensor.device}")
        
        # 测试内存使用情况
        memory_usage = manager.get_memory_usage()
        for device, info in memory_usage.items():
            if 'percent' in info:
                print(f"📊 {device} 内存使用: {info['percent']:.1f}%")
        
        # 测试内存释放
        manager.release_tensor(tensor)
        print("✅ 内存释放成功")
        
        # 清理
        cleanup_gpu_memory_manager()
        print("✅ 内存管理器清理完成")
        
        return True
        
    except Exception as e:
        print(f"❌ GPU内存管理器测试失败: {e}")
        return False

def test_gpu_processor():
    """测试GPU加速处理器"""
    print("=== GPU加速处理器测试 ===")
    
    try:
        from gpu_accelerated_processor import get_gpu_processor, cleanup_gpu_processor
        
        if not torch.cuda.is_available():
            print("❌ 没有可用的CUDA设备")
            return False
            
        # 初始化处理器
        processor = get_gpu_processor(device_id=0)
        print("✅ GPU处理器初始化成功")
        
        # 创建测试图像
        test_image = np.random.randint(0, 255, (640, 640, 3), dtype=np.uint8)
        print(f"📷 创建测试图像: {test_image.shape}")
        
        # 测试预处理
        start_time = time.time()
        processed_tensor = processor.preprocess_image_gpu(test_image, target_size=(320, 320))
        preprocess_time = (time.time() - start_time) * 1000
        
        print(f"✅ GPU预处理完成: {processed_tensor.shape}, 设备: {processed_tensor.device}")
        print(f"⏱️ 预处理时间: {preprocess_time:.2f}ms")
        
        # 创建模拟检测结果
        mock_detections = np.random.rand(1, 25200, 85).astype(np.float32)
        
        # 测试后处理
        start_time = time.time()
        results = processor.postprocess_detections_gpu(
            mock_detections, 
            confidence_threshold=0.5,
            image_shape=(640, 640)
        )
        postprocess_time = (time.time() - start_time) * 1000
        
        print(f"✅ GPU后处理完成: {results.shape}")
        print(f"⏱️ 后处理时间: {postprocess_time:.2f}ms")
        
        # 获取性能统计
        stats = processor.get_performance_stats()
        print(f"📊 平均预处理时间: {stats.get('avg_preprocess_time', 0):.2f}ms")
        print(f"📊 平均后处理时间: {stats.get('avg_postprocess_time', 0):.2f}ms")
        print(f"📊 处理次数: {stats.get('process_count', 0)}")
        
        # 清理
        cleanup_gpu_processor()
        print("✅ GPU处理器清理完成")
        
        return True
        
    except Exception as e:
        print(f"❌ GPU处理器测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_memory_optimization():
    """测试内存优化效果"""
    print("=== 内存优化效果测试 ===")
    
    # 获取初始内存使用情况
    process = psutil.Process()
    initial_memory = process.memory_info().rss / 1024**2  # MB
    print(f"🔍 初始内存使用: {initial_memory:.1f}MB")
    
    # 模拟CPU密集型图像处理
    print("🔄 模拟CPU密集型处理...")
    cpu_times = []
    for i in range(10):
        start_time = time.time()
        
        # 创建大图像
        image = np.random.randint(0, 255, (1920, 1080, 3), dtype=np.uint8)
        
        # CPU图像处理
        resized = torch.nn.functional.interpolate(
    torch.from_numpy(image).permute(2, 0, 1).float().unsqueeze(0).to('cuda'),
    size=(320, 320), mode='bilinear', align_corners=False
).squeeze(0).permute(1, 2, 0).cpu().numpy().astype(np.uint8)
        normalized = (torch.from_numpy(resized).float().to('cuda') / 255.0).cpu().numpy()
        transposed = np.transpose(normalized, (2, 0, 1))
        
        cpu_time = (time.time() - start_time) * 1000
        cpu_times.append(cpu_time)
        
        del image, resized, normalized, transposed
    
    avg_cpu_time = np.mean(cpu_times)
    cpu_memory = process.memory_info().rss / 1024**2
    print(f"⏱️ CPU平均处理时间: {avg_cpu_time:.2f}ms")
    print(f"💾 CPU处理后内存: {cpu_memory:.1f}MB")
    
    # 强制垃圾回收
    gc.collect()
    
    # 模拟GPU加速处理（如果可用）
    if torch.cuda.is_available():
        print("🚀 模拟GPU加速处理...")
        gpu_times = []
        
        for i in range(10):
            start_time = time.time()
            
            # 创建GPU张量
            image_tensor = torch.randint(0, 255, (1920, 1080, 3), dtype=torch.uint8, device='cuda')
            
            # GPU图像处理
            resized = torch.nn.functional.interpolate(
                image_tensor.permute(2, 0, 1).unsqueeze(0).float(),
                size=(320, 320),
                mode='bilinear'
            )
            normalized = resized / 255.0
            
            # 同步GPU操作
            torch.cuda.synchronize()
            
            gpu_time = (time.time() - start_time) * 1000
            gpu_times.append(gpu_time)
            
            del image_tensor, resized, normalized
        
        avg_gpu_time = np.mean(gpu_times)
        gpu_memory = process.memory_info().rss / 1024**2
        
        print(f"⏱️ GPU平均处理时间: {avg_gpu_time:.2f}ms")
        print(f"💾 GPU处理后内存: {gpu_memory:.1f}MB")
        print(f"🚀 性能提升: {((avg_cpu_time - avg_gpu_time) / avg_cpu_time * 100):.1f}%")
        print(f"💾 内存节省: {cpu_memory - gpu_memory:.1f}MB")
        
        # 清理GPU内存
        torch.cuda.empty_cache()
    
    final_memory = process.memory_info().rss / 1024**2
    print(f"🔍 最终内存使用: {final_memory:.1f}MB")
    print()

def main():
    """主测试函数"""
    print("🧪 GPU加速功能集成测试")
    print("=" * 50)
    
    # 测试GPU可用性
    test_gpu_availability()
    
    # 测试GPU内存管理器
    memory_manager_ok = test_gpu_memory_manager()
    print()
    
    # 测试GPU处理器
    processor_ok = test_gpu_processor()
    print()
    
    # 测试内存优化效果
    test_memory_optimization()
    
    # 总结
    print("=== 测试总结 ===")
    print(f"GPU内存管理器: {'✅ 通过' if memory_manager_ok else '❌ 失败'}")
    print(f"GPU加速处理器: {'✅ 通过' if processor_ok else '❌ 失败'}")
    
    if memory_manager_ok and processor_ok:
        print("🎉 所有GPU加速功能测试通过！")
        print("💡 建议: 可以在main_onnx.py中启用GPU加速功能")
    else:
        print("⚠️ 部分功能测试失败，请检查GPU环境配置")
    
    print("\n📋 使用建议:")
    print("1. 确保CUDA驱动和PyTorch版本兼容")
    print("2. 根据GPU显存大小调整内存池配置")
    print("3. 监控GPU利用率和内存使用情况")
    print("4. 在生产环境中逐步启用GPU加速功能")

if __name__ == "__main__":
    main()