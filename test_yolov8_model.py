"""
YOLOv8模型测试脚本
用于验证YOLOv8头部检测模型是否正常工作
"""

import os
import sys
import time
import cv2
import numpy as np
import torch
import torch.nn.functional as F
from model_config import ModelConfig

def test_yolov8_model(model_path):
    """测试YOLOv8模型"""
    print(f"测试模型: {model_path}")
    
    if not os.path.exists(model_path):
        print(f"错误: 模型文件不存在: {model_path}")
        return False
    
    try:
        from ultralytics import YOLO
        
        # 加载模型
        print("正在加载模型...")
        model = YOLO(model_path)
        print("✓ 模型加载成功")
        
        # 创建测试图像
        print("创建测试图像...")
        test_img = np.random.randint(0, 255, (640, 640, 3), dtype=np.uint8)
        
        # 进行检测
        print("进行检测测试...")
        start_time = time.time()
        results = model(test_img, conf=0.5, verbose=False)
        inference_time = time.time() - start_time
        
        print(f"✓ 检测完成，耗时: {inference_time:.3f}秒")
        
        # 分析结果
        if results and len(results) > 0:
            result = results[0]
            if result.boxes is not None:
                num_detections = len(result.boxes)
                print(f"检测到 {num_detections} 个目标")
                
                if num_detections > 0:
                    confidences = result.boxes.conf.cpu().numpy()
                    print(f"置信度范围: {confidences.min():.3f} - {confidences.max():.3f}")
            else:
                print("未检测到任何目标")
        
        return True
        
    except ImportError:
        print("错误: 缺少ultralytics库")
        print("请安装: pip install ultralytics")
        return False
    except Exception as e:
        print(f"测试失败: {e}")
        return False

def test_current_model():
    """测试当前配置的模型"""
    config = ModelConfig()
    current_model = config.get_current_model()
    
    print("当前模型信息:")
    print(f"  名称: {config.config['current_model']}")
    print(f"  类型: {current_model['type']}")
    print(f"  路径: {current_model['path']}")
    print(f"  描述: {current_model['description']}")
    print()
    
    if current_model['type'] == 'yolov8':
        return test_yolov8_model(current_model['path'])
    else:
        print(f"当前模型类型 '{current_model['type']}' 不支持此测试")
        return False

def benchmark_model(model_path, num_runs=10):
    """性能基准测试"""
    print(f"性能基准测试: {model_path}")
    print(f"测试次数: {num_runs}")
    
    try:
        from ultralytics import YOLO
        
        model = YOLO(model_path)
        test_img = np.random.randint(0, 255, (640, 640, 3), dtype=np.uint8)
        
        # 预热
        print("预热模型...")
        for _ in range(3):
            model(test_img, verbose=False)
        
        # 基准测试
        print("开始基准测试...")
        times = []
        
        for i in range(num_runs):
            start_time = time.time()
            results = model(test_img, conf=0.5, verbose=False)
            end_time = time.time()
            
            inference_time = end_time - start_time
            times.append(inference_time)
            
            print(f"运行 {i+1}/{num_runs}: {inference_time:.3f}秒")
        
        # 统计结果
        avg_time = np.mean(times)
        min_time = np.min(times)
        max_time = np.max(times)
        std_time = np.std(times)
        fps = 1.0 / avg_time
        
        print(f"\n性能统计:")
        print(f"  平均推理时间: {avg_time:.3f}秒")
        print(f"  最快推理时间: {min_time:.3f}秒")
        print(f"  最慢推理时间: {max_time:.3f}秒")
        print(f"  标准差: {std_time:.3f}秒")
        print(f"  平均FPS: {fps:.1f}")
        
        return True
        
    except Exception as e:
        print(f"基准测试失败: {e}")
        return False

def test_detection_with_screenshot():
    """使用屏幕截图测试检测"""
    print("屏幕截图检测测试")
    
    try:
        import mss
        from ultralytics import YOLO
        
        config = ModelConfig()
        current_model = config.get_current_model()
        
        if current_model['type'] != 'yolov8':
            print("当前模型不是YOLOv8类型")
            return False
        
        # 加载模型
        model = YOLO(current_model['path'])
        
        # 截取屏幕
        sct = mss.mss()
        monitor = sct.monitors[1]  # 主显示器
        
        print("正在截取屏幕...")
        screenshot = sct.grab(monitor)
        img = torch.tensor(screenshot, device='cuda').cpu().numpy()
        img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
        
        print(f"屏幕截图尺寸: {img.shape}")
        
        # 进行检测
        print("正在检测...")
        results = model(img, conf=0.5, verbose=False)
        
        # 分析结果
        if results and len(results) > 0:
            result = results[0]
            if result.boxes is not None and len(result.boxes) > 0:
                boxes = result.boxes.xyxy.cpu().numpy()
                confidences = result.boxes.conf.cpu().numpy()
                
                print(f"检测到 {len(boxes)} 个目标:")
                for i, (box, conf) in enumerate(zip(boxes, confidences)):
                    x1, y1, x2, y2 = box
                    width = x2 - x1
                    height = y2 - y1
                    print(f"  目标 {i+1}: 位置({x1:.0f},{y1:.0f},{x2:.0f},{y2:.0f}) 大小({width:.0f}x{height:.0f}) 置信度({conf:.3f})")
                
                # 保存带检测框的图像
                output_img = img.copy()
                for box, conf in zip(boxes, confidences):
                    x1, y1, x2, y2 = map(int, box)
                    cv2.rectangle(output_img, (x1, y1), (x2, y2), (0, 255, 0), 2)
                    cv2.putText(output_img, f'{conf:.2f}', (x1, y1-10), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
                
                output_path = "detection_test_result.jpg"
                cv2.imwrite(output_path, output_img)
                print(f"检测结果已保存到: {output_path}")
                
            else:
                print("未检测到任何目标")
        
        return True
        
    except ImportError as e:
        print(f"缺少依赖库: {e}")
        return False
    except Exception as e:
        print(f"屏幕截图检测失败: {e}")
        return False

def main():
    """主菜单"""
    while True:
        print("\nYOLOv8模型测试工具")
        print("=" * 30)
        print("1. 测试当前配置的模型")
        print("2. 测试指定模型文件")
        print("3. 性能基准测试")
        print("4. 屏幕截图检测测试")
        print("5. 查看模型配置")
        print("0. 退出")
        
        choice = input("\n请选择操作 (0-5): ").strip()
        
        if choice == "1":
            test_current_model()
            
        elif choice == "2":
            model_path = input("请输入模型文件路径: ").strip()
            if model_path:
                test_yolov8_model(model_path)
            
        elif choice == "3":
            model_path = input("请输入模型文件路径 (留空使用当前模型): ").strip()
            if not model_path:
                config = ModelConfig()
                current_model = config.get_current_model()
                model_path = current_model['path']
            
            num_runs = input("测试次数 (默认10): ").strip()
            try:
                num_runs = int(num_runs) if num_runs else 10
            except ValueError:
                num_runs = 10
            
            benchmark_model(model_path, num_runs)
            
        elif choice == "4":
            test_detection_with_screenshot()
            
        elif choice == "5":
            config = ModelConfig()
            config.print_model_status()
            
        elif choice == "0":
            print("退出测试工具")
            break
            
        else:
            print("无效选择，请重试")

if __name__ == "__main__":
    main()