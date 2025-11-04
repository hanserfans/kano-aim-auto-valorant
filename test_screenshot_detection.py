#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
YOLOv8截图检测测试脚本
测试当前模型能否检测截图并绘制头部框
"""

import os
import sys
import cv2
import numpy as np
import torch
import mss
import time
from pathlib import Path

# 导入配置
from config import (
    yolov8Settings, yolov8ModelPath, currentYOLOv8Model, 
    yolov8Capture, headshot_mode, screenShotHeight, screenShotWidth
)

def load_yolov8_model():
    """加载YOLOv8模型"""
    try:
        from ultralytics import YOLO
        
        # 获取模型路径
        model_path = yolov8ModelPath.get(currentYOLOv8Model, 'models/valorant/best.pt')
        print(f"📁 加载模型: {model_path}")
        
        if not os.path.exists(model_path):
            print(f"❌ 模型文件不存在: {model_path}")
            return None
        
        # 加载模型
        model = YOLO(model_path)
        
        # 设置设备
        device = yolov8Settings['device']
        if device == 'cuda' and not torch.cuda.is_available():
            device = 'cpu'
            print("⚠️ CUDA不可用，切换到CPU")
        
        model.to(device)
        print(f"✅ 模型加载成功，使用设备: {device}")
        
        return model
        
    except Exception as e:
        print(f"❌ 模型加载失败: {e}")
        return None

def capture_screenshot():
    """捕获屏幕截图"""
    try:
        with mss.mss() as sct:
            # 获取主显示器
            monitor = sct.monitors[1]
            
            # 计算FOV区域
            fov_width = yolov8Capture['fov_width']
            fov_height = yolov8Capture['fov_height']
            
            # 屏幕中心
            center_x = monitor['width'] // 2
            center_y = monitor['height'] // 2
            
            # FOV区域
            left = center_x - fov_width // 2
            top = center_y - fov_height // 2
            
            capture_area = {
                'left': left,
                'top': top,
                'width': fov_width,
                'height': fov_height
            }
            
            # 捕获截图
            screenshot = sct.grab(capture_area)
            img = torch.tensor(screenshot, device='cuda').cpu().numpy()
            img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
            
            print(f"📸 截图成功，区域: {fov_width}x{fov_height} at ({left}, {top})")
            return img, capture_area
            
    except Exception as e:
        print(f"❌ 截图失败: {e}")
        return None, None

def calculate_head_position(center_x, center_y, box_height, headshot_mode=True):
    """
    计算头部位置
    基于现有代码的头部计算逻辑
    """
    if headshot_mode:
        # 头部偏移比例 - 从代码中看到使用0.38
        headshot_offset = box_height * 0.38
    else:
        # 身体中心偏移
        headshot_offset = box_height * 0.2
    
    # 头部位置（头部在目标中心上方）
    head_x = center_x
    head_y = center_y - headshot_offset  # 向上偏移
    
    return head_x, head_y

def detect_and_draw(model, img):
    """检测目标并绘制框"""
    try:
        # 调整图像尺寸到模型输入尺寸
        input_width = yolov8Capture['input_width']
        input_height = yolov8Capture['input_height']
        
        # 保存原始尺寸用于坐标转换
        orig_height, orig_width = img.shape[:2]
        
        # 缩放图像
        resized_img = torch.nn.functional.interpolate(
    torch.from_numpy(img).permute(2, 0, 1).float().unsqueeze(0).to('cuda'),
    size=(input_width, input_height), mode='bilinear', align_corners=False
).squeeze(0).permute(1, 2, 0).cpu().numpy().astype(np.uint8)
        
        # YOLOv8推理
        results = model.predict(
            resized_img,
            conf=yolov8Settings['confidence'],
            iou=yolov8Settings['iou_threshold'],
            max_det=yolov8Settings['max_detections'],
            classes=yolov8Settings['classes'],
            agnostic_nms=yolov8Settings['agnostic_nms'],
            verbose=False
        )
        
        # 创建显示图像（使用原始尺寸）
        display_img = img.copy()
        
        detections = []
        
        if results and len(results) > 0:
            result = results[0]
            
            if hasattr(result, 'boxes') and result.boxes is not None:
                boxes = result.boxes
                
                for i, box in enumerate(boxes):
                    # 获取边界框坐标（相对于缩放后的图像）
                    x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                    confidence = box.conf[0].cpu().numpy()
                    class_id = int(box.cls[0].cpu().numpy())
                    
                    # 转换坐标到原始图像尺寸
                    x1 = int(x1 * orig_width / input_width)
                    y1 = int(y1 * orig_height / input_height)
                    x2 = int(x2 * orig_width / input_width)
                    y2 = int(y2 * orig_height / input_height)
                    
                    # 计算中心点和尺寸
                    center_x = (x1 + x2) / 2
                    center_y = (y1 + y2) / 2
                    box_width = x2 - x1
                    box_height = y2 - y1
                    
                    # 获取类别名称
                    class_names = {0: 'enemyBody', 1: 'enemyHead'}
                    class_name = class_names.get(class_id, f'class_{class_id}')
                    
                    # 绘制检测框
                    color = (0, 255, 0) if class_id == 0 else (255, 0, 0)  # 身体绿色，头部红色
                    cv2.rectangle(display_img, (x1, y1), (x2, y2), color, 2)
                    
                    # 绘制标签
                    label = f"{class_name}: {confidence:.2f}"
                    label_size = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 2)[0]
                    cv2.rectangle(display_img, (x1, y1 - label_size[1] - 10), 
                                 (x1 + label_size[0], y1), color, -1)
                    cv2.putText(display_img, label, (x1, y1 - 5), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)
                    
                    # 计算头部位置（仅对身体检测）
                    if class_id == 0:  # enemyBody
                        head_x, head_y = calculate_head_position(
                            center_x, center_y, box_height, headshot_mode
                        )
                        
                        # 绘制头部标记
                        cv2.circle(display_img, (int(head_x), int(head_y)), 8, (0, 0, 255), -1)
                        cv2.circle(display_img, (int(head_x), int(head_y)), 12, (0, 0, 255), 2)
                        cv2.putText(display_img, "HEAD", (int(head_x) + 15, int(head_y)), 
                                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
                        
                        # 绘制中心点
                        cv2.circle(display_img, (int(center_x), int(center_y)), 5, (255, 255, 0), -1)
                        cv2.putText(display_img, "CENTER", (int(center_x) + 10, int(center_y)), 
                                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 2)
                        
                        # 绘制连接线
                        cv2.line(display_img, (int(center_x), int(center_y)), 
                                (int(head_x), int(head_y)), (255, 0, 255), 2)
                    
                    # 保存检测信息
                    detections.append({
                        'class_id': class_id,
                        'class_name': class_name,
                        'confidence': confidence,
                        'bbox': (x1, y1, x2, y2),
                        'center': (center_x, center_y),
                        'size': (box_width, box_height)
                    })
        
        # 绘制屏幕中心十字线
        center_x = orig_width // 2
        center_y = orig_height // 2
        cv2.line(display_img, (center_x - 20, center_y), (center_x + 20, center_y), (255, 255, 255), 2)
        cv2.line(display_img, (center_x, center_y - 20), (center_x, center_y + 20), (255, 255, 255), 2)
        cv2.putText(display_img, "CROSSHAIR", (center_x + 25, center_y), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)
        
        # 显示检测信息
        info_y = 30
        cv2.putText(display_img, f"Detections: {len(detections)}", 
                   (10, info_y), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        cv2.putText(display_img, f"Model: {currentYOLOv8Model}", 
                   (10, info_y + 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        cv2.putText(display_img, f"Headshot Mode: {'ON' if headshot_mode else 'OFF'}", 
                   (10, info_y + 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        return display_img, detections
        
    except Exception as e:
        print(f"❌ 检测失败: {e}")
        return img, []

def main():
    """主函数"""
    print("🎯 YOLOv8截图检测测试")
    print("=" * 50)
    
    # 显示当前配置
    print(f"📋 当前配置:")
    print(f"   模型: {currentYOLOv8Model}")
    print(f"   模型路径: {yolov8ModelPath.get(currentYOLOv8Model)}")
    print(f"   FOV: {yolov8Capture['fov_width']}x{yolov8Capture['fov_height']}")
    print(f"   输入尺寸: {yolov8Capture['input_width']}x{yolov8Capture['input_height']}")
    print(f"   置信度: {yolov8Settings['confidence']}")
    print(f"   检测类别: {yolov8Settings['classes']}")
    print(f"   头部瞄准: {'启用' if headshot_mode else '禁用'}")
    print()
    
    # 加载模型
    model = load_yolov8_model()
    if model is None:
        return
    
    print("🎮 操作说明:")
    print("   按 'c' 键捕获截图并检测")
    print("   按 's' 键保存当前检测结果")
    print("   按 'q' 键退出")
    print()
    
    cv2.namedWindow('YOLOv8 Detection Test', cv2.WINDOW_NORMAL)
    cv2.resizeWindow('YOLOv8 Detection Test', 800, 600)
    
    # 创建一个空白图像作为初始显示
    blank_img = np.zeros((400, 600, 3), dtype=np.uint8)
    cv2.putText(blank_img, "Press 'c' to capture screenshot", 
               (50, 200), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    cv2.imshow('YOLOv8 Detection Test', blank_img)
    
    save_counter = 0
    
    while True:
        key = cv2.waitKey(1) & 0xFF
        
        if key == ord('c'):
            print("📸 捕获截图中...")
            
            # 捕获截图
            img, capture_area = capture_screenshot()
            if img is None:
                continue
            
            # 检测并绘制
            start_time = time.time()
            result_img, detections = detect_and_draw(model, img)
            end_time = time.time()
            
            # 显示结果
            cv2.imshow('YOLOv8 Detection Test', result_img)
            
            # 打印检测结果
            print(f"⚡ 检测完成，耗时: {(end_time - start_time)*1000:.1f}ms")
            print(f"🎯 检测到 {len(detections)} 个目标:")
            
            for i, det in enumerate(detections):
                print(f"   目标 {i+1}: {det['class_name']} (置信度: {det['confidence']:.2f})")
                print(f"           位置: {det['center']}")
                print(f"           尺寸: {det['size']}")
                
                # 如果是身体检测，显示头部计算
                if det['class_id'] == 0:  # enemyBody
                    head_x, head_y = calculate_head_position(
                        det['center'][0], det['center'][1], 
                        det['size'][1], headshot_mode
                    )
                    print(f"           计算头部位置: ({head_x:.1f}, {head_y:.1f})")
                    
                    # 计算头部偏移量
                    offset = det['size'][1] * (0.38 if headshot_mode else 0.2)
                    print(f"           头部偏移量: {offset:.1f}px")
            
            print()
        
        elif key == ord('s'):
            # 保存当前显示的图像
            save_counter += 1
            filename = f"detection_result_{save_counter:03d}.png"
            
            # 获取当前显示的图像
            current_img = cv2.getWindowImageRect('YOLOv8 Detection Test')
            if current_img is not None:
                cv2.imwrite(filename, current_img)
                print(f"💾 检测结果已保存: {filename}")
            
        elif key == ord('q'):
            print("👋 退出测试")
            break
    
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()