#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
瓦洛兰特YOLOv8模型测试脚本
测试模型加载和基本推理功能
"""

import os
import sys
import torch
from pathlib import Path

def test_valorant_model():
    """测试瓦洛兰特YOLOv8模型"""
    
    print("🎯 瓦洛兰特YOLOv8模型测试")
    print("=" * 50)
    
    # 模型路径
    model_path = "models/valorant/best.pt"
    
    # 1. 检查模型文件是否存在
    print(f"📁 检查模型文件: {model_path}")
    if not os.path.exists(model_path):
        print(f"❌ 模型文件不存在: {model_path}")
        return False
    
    file_size = os.path.getsize(model_path) / (1024 * 1024)  # MB
    print(f"✅ 模型文件存在，大小: {file_size:.1f} MB")
    
    # 2. 检查ultralytics是否安装
    try:
        from ultralytics import YOLO
        print("✅ Ultralytics库已安装")
    except ImportError:
        print("❌ Ultralytics库未安装")
        print("请运行: pip install ultralytics")
        return False
    
    # 3. 尝试加载模型
    try:
        print(f"🔄 加载模型: {model_path}")
        model = YOLO(model_path)
        print("✅ 模型加载成功")
        
        # 4. 检查模型信息
        print("\n📊 模型信息:")
        print(f"   - 模型类型: {type(model.model).__name__}")
        
        # 获取模型的类别名称
        if hasattr(model.model, 'names'):
            class_names = model.model.names
            print(f"   - 检测类别: {class_names}")
            print(f"   - 类别数量: {len(class_names)}")
        
        # 5. 检查设备支持
        device = 'cuda' if torch.cuda.is_available() else 'cpu'
        print(f"   - 推荐设备: {device}")
        
        if torch.cuda.is_available():
            gpu_name = torch.cuda.get_device_name(0)
            gpu_memory = torch.cuda.get_device_properties(0).total_memory / (1024**3)
            print(f"   - GPU: {gpu_name}")
            print(f"   - GPU内存: {gpu_memory:.1f} GB")
        
        # 6. 测试模型推理（使用虚拟输入）
        print("\n🧪 测试模型推理:")
        try:
            import numpy as np
            
            # 创建虚拟图像 (416x416x3)
            dummy_image = np.random.randint(0, 255, (416, 416, 3), dtype=np.uint8)
            
            # 进行推理测试
            results = model.predict(dummy_image, verbose=False)
            print("✅ 模型推理测试成功")
            
            # 显示推理结果信息
            if results and len(results) > 0:
                result = results[0]
                if hasattr(result, 'boxes') and result.boxes is not None:
                    num_detections = len(result.boxes)
                    print(f"   - 检测到 {num_detections} 个目标")
                else:
                    print("   - 未检测到目标（正常，因为是随机图像）")
            
        except Exception as e:
            print(f"⚠️ 推理测试失败: {e}")
        
        print("\n🎉 模型测试完成！")
        print("\n📋 使用建议:")
        print("1. 运行主程序: python main_yolov8.py")
        print("2. 确保config.py中设置:")
        print("   - useYOLOv8 = True")
        print("   - currentYOLOv8Model = 'valorant'")
        print("3. 在瓦洛兰特游戏中测试效果")
        
        return True
        
    except Exception as e:
        print(f"❌ 模型加载失败: {e}")
        print("\n🔧 可能的解决方案:")
        print("1. 检查模型文件是否完整")
        print("2. 更新ultralytics: pip install --upgrade ultralytics")
        print("3. 检查PyTorch版本兼容性")
        return False

def check_dependencies():
    """检查依赖项"""
    print("\n🔍 检查依赖项:")
    
    dependencies = [
        ('torch', 'PyTorch'),
        ('ultralytics', 'Ultralytics YOLOv8'),
        ('cv2', 'OpenCV'),
        ('numpy', 'NumPy'),
        ('PIL', 'Pillow')
    ]
    
    missing = []
    for module, name in dependencies:
        try:
            __import__(module)
            print(f"✅ {name}")
        except ImportError:
            print(f"❌ {name} (未安装)")
            missing.append(name)
    
    if missing:
        print(f"\n⚠️ 缺少依赖项: {', '.join(missing)}")
        print("请运行: pip install ultralytics opencv-python pillow")
        return False
    
    return True

if __name__ == "__main__":
    print("🚀 开始瓦洛兰特YOLOv8模型测试\n")
    
    # 检查依赖项
    if not check_dependencies():
        sys.exit(1)
    
    # 测试模型
    if test_valorant_model():
        print("\n✅ 所有测试通过！你的瓦洛兰特模型已准备就绪。")
    else:
        print("\n❌ 测试失败，请检查上述错误信息。")
        sys.exit(1)