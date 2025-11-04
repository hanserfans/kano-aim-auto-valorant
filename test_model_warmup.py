#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
YOLOv8模型预热测试脚本
测试修复后的配置是否能正常预热模型
"""

import os
import sys
import torch
import numpy as np
from config import yolov8Settings, yolov8ModelPath, currentYOLOv8Model

def test_model_warmup():
    """测试YOLOv8模型预热"""
    
    print("🔥 YOLOv8模型预热测试")
    print("=" * 50)
    
    try:
        from ultralytics import YOLO
        print("✅ Ultralytics库导入成功")
    except ImportError:
        print("❌ Ultralytics库未安装")
        return False
    
    # 获取模型路径
    model_path = yolov8ModelPath.get(currentYOLOv8Model, 'models/valorant/best.pt')
    print(f"📁 模型路径: {model_path}")
    
    if not os.path.exists(model_path):
        print(f"❌ 模型文件不存在: {model_path}")
        return False
    
    try:
        # 1. 加载模型
        print("🔄 加载YOLOv8模型...")
        model = YOLO(model_path)
        print("✅ 模型加载成功")
        
        # 2. 设置设备
        device = yolov8Settings['device']
        if device == 'cuda' and not torch.cuda.is_available():
            device = 'cpu'
            print("⚠️ CUDA不可用，切换到CPU")
        
        print(f"🖥️ 使用设备: {device}")
        
        # 3. 移动模型到指定设备
        model.to(device)
        
        # 4. 设置精度
        use_half = yolov8Settings.get('use_half_precision', False)
        print(f"🔢 半精度模式: {'启用' if use_half else '禁用'}")
        
        if use_half and device == 'cuda':
            model.half()
            print("✅ 模型转换为半精度")
        
        # 5. 创建测试输入
        input_size = (416, 416, 3)  # 从yolov8Capture配置获取
        print(f"📐 输入尺寸: {input_size}")
        
        # 创建随机测试图像
        test_image = np.random.randint(0, 255, input_size, dtype=np.uint8)
        
        # 6. 模型预热
        print("🔥 开始模型预热...")
        
        # 预热推理
        with torch.no_grad():
            results = model.predict(
                test_image,
                conf=yolov8Settings['confidence'],
                iou=yolov8Settings['iou_threshold'],
                max_det=yolov8Settings['max_detections'],
                classes=yolov8Settings['classes'],
                agnostic_nms=yolov8Settings['agnostic_nms'],
                verbose=False
            )
        
        print("✅ 模型预热成功！")
        
        # 7. 显示预热结果
        if results and len(results) > 0:
            result = results[0]
            if hasattr(result, 'boxes') and result.boxes is not None:
                num_detections = len(result.boxes)
                print(f"📊 检测结果: {num_detections} 个目标")
            else:
                print("📊 检测结果: 0 个目标 (正常，随机图像)")
        
        # 8. 性能测试
        print("\n⚡ 性能测试 (10次推理)...")
        import time
        
        start_time = time.time()
        for i in range(10):
            with torch.no_grad():
                _ = model.predict(test_image, verbose=False)
        end_time = time.time()
        
        avg_time = (end_time - start_time) / 10
        fps = 1.0 / avg_time
        
        print(f"📈 平均推理时间: {avg_time*1000:.1f}ms")
        print(f"📈 预估FPS: {fps:.1f}")
        
        print("\n🎉 所有测试通过！模型预热修复成功。")
        return True
        
    except Exception as e:
        print(f"❌ 模型预热失败: {e}")
        print(f"错误类型: {type(e).__name__}")
        
        # 提供解决建议
        if "dtype" in str(e).lower():
            print("\n🔧 数据类型错误解决建议:")
            print("1. 确保 use_half_precision = False")
            print("2. 检查模型是否与当前PyTorch版本兼容")
        elif "cuda" in str(e).lower():
            print("\n🔧 CUDA错误解决建议:")
            print("1. 尝试设置 device = 'cpu'")
            print("2. 检查CUDA和PyTorch版本兼容性")
        
        return False

def show_current_config():
    """显示当前配置"""
    print("\n📋 当前YOLOv8配置:")
    print(f"   模型: {currentYOLOv8Model}")
    print(f"   路径: {yolov8ModelPath.get(currentYOLOv8Model)}")
    print(f"   设备: {yolov8Settings['device']}")
    print(f"   半精度: {yolov8Settings['use_half_precision']}")
    print(f"   置信度: {yolov8Settings['confidence']}")
    print(f"   检测类别: {yolov8Settings['classes']}")

if __name__ == "__main__":
    print("🚀 开始YOLOv8模型预热测试\n")
    
    show_current_config()
    
    if test_model_warmup():
        print("\n✅ 测试完成！现在可以正常运行 main_yolov8.py")
    else:
        print("\n❌ 测试失败，请检查配置或模型文件")
        sys.exit(1)