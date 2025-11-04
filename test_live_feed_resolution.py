#!/usr/bin/env python3
"""
Live Feed分辨率测试脚本
测试Live Feed显示的实际分辨率和清晰度
"""

import cv2
import numpy as np
from enhanced_detection_config import EnhancedDetectionConfig
from screenshot_optimizer import ScreenshotOptimizer
from config import screenShotHeight, screenShotWidth

def test_live_feed_resolution():
    """测试Live Feed分辨率"""
    print("=== Live Feed分辨率测试 ===")
    
    # 初始化增强检测配置
    enhanced_config = EnhancedDetectionConfig()
    print(f"增强检测配置:")
    print(f"  - BASE_CAPTURE_SIZE: {enhanced_config.BASE_CAPTURE_SIZE}")
    print(f"  - ENHANCEMENT_FACTOR: {enhanced_config.ENHANCEMENT_FACTOR}")
    print(f"  - CAPTURE_SIZE: {enhanced_config.CAPTURE_SIZE}")
    
    # 初始化截图优化器
    screenshot_optimizer = ScreenshotOptimizer()
    
    print(f"\n基础配置:")
    print(f"  - screenShotHeight: {screenShotHeight}")
    print(f"  - screenShotWidth: {screenShotWidth}")
    
    # 模拟截图过程
    print(f"\n开始截图测试...")
    
    # 获取截图区域
    capture_region = enhanced_config.get_center_capture_region()
    print(f"截图区域: {capture_region}")
    
    # 模拟截图
    try:
        # 使用截图优化器获取帧
        frame = screenshot_optimizer.get_optimized_frame(use_cache=False)
        if frame is not None:
            print(f"原始截图尺寸: {frame.shape[1]}x{frame.shape[0]}")
            
            # 创建display_img（模拟main_onnx.py中的逻辑）
            display_img = frame.copy()
            print(f"display_img尺寸: {display_img.shape[1]}x{display_img.shape[0]}")
            
            # 模拟Live Feed显示
            print(f"\n=== Live Feed显示测试 ===")
            
            # 在图像上添加分辨率信息
            height, width = display_img.shape[:2]
            cv2.putText(display_img, f"Resolution: {width}x{height}", 
                       (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            cv2.putText(display_img, f"CAPTURE_SIZE: {enhanced_config.CAPTURE_SIZE}", 
                       (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
            cv2.putText(display_img, "Press 'q' to quit", 
                       (10, height - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            
            # 显示Live Feed
            cv2.imshow('Live Feed Resolution Test', display_img)
            print(f"Live Feed显示尺寸: {width}x{height}")
            print(f"期望尺寸: {enhanced_config.CAPTURE_SIZE}x{enhanced_config.CAPTURE_SIZE}")
            
            if width == enhanced_config.CAPTURE_SIZE and height == enhanced_config.CAPTURE_SIZE:
                print("✅ 分辨率匹配！")
            else:
                print("❌ 分辨率不匹配！")
                print(f"   实际: {width}x{height}")
                print(f"   期望: {enhanced_config.CAPTURE_SIZE}x{enhanced_config.CAPTURE_SIZE}")
            
            print("\n按 'q' 键退出测试...")
            while True:
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    break
            
            cv2.destroyAllWindows()
            
        else:
            print("❌ 无法获取截图")
            
    except Exception as e:
        print(f"❌ 测试失败: {e}")

if __name__ == "__main__":
    test_live_feed_resolution()