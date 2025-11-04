#!/usr/bin/env python3
"""
Live Feed显示测试脚本
验证截图区域和Live Feed显示的一致性
"""

import cv2
import numpy as np
import time
import sys
import os

# 添加项目路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from enhanced_detection_config import EnhancedDetectionConfig

def test_live_feed_display():
    """测试Live Feed显示"""
    print("🔍 Live Feed显示测试")
    print("=" * 60)
    
    # 初始化增强检测配置
    enhanced_config = EnhancedDetectionConfig()
    
    # 获取屏幕分辨率
    import tkinter as tk
    root = tk.Tk()
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    root.destroy()
    
    print(f"屏幕分辨率: {screen_width}x{screen_height}")
    
    # 获取截图区域
    region = enhanced_config.get_capture_region()
    left, top, right, bottom = region
    region_width = right - left
    region_height = bottom - top
    
    print(f"截图区域: ({left}, {top}, {right}, {bottom})")
    print(f"区域大小: {region_width}x{region_height}")
    
    # 验证区域是否居中
    center_x = left + region_width // 2
    center_y = top + region_height // 2
    expected_center_x = screen_width // 2
    expected_center_y = screen_height // 2
    
    print(f"区域中心: ({center_x}, {center_y})")
    print(f"屏幕中心: ({expected_center_x}, {expected_center_y})")
    print(f"偏移量: ({center_x - expected_center_x}, {center_y - expected_center_y})")
    
    if abs(center_x - expected_center_x) <= 1 and abs(center_y - expected_center_y) <= 1:
        print("✅ 截图区域正确居中")
    else:
        print("❌ 截图区域未正确居中")
    
    # 创建测试图像
    print("\n📸 创建测试图像...")
    
    # 创建一个640x640的测试图像，模拟截图
    test_image = np.zeros((640, 640, 3), dtype=np.uint8)
    
    # 绘制网格和标识
    for i in range(0, 640, 64):
        cv2.line(test_image, (i, 0), (i, 640), (100, 100, 100), 1)
        cv2.line(test_image, (0, i), (640, i), (100, 100, 100), 1)
    
    # 绘制中心十字
    cv2.line(test_image, (320, 0), (320, 640), (0, 255, 0), 2)
    cv2.line(test_image, (0, 320), (640, 320), (0, 255, 0), 2)
    
    # 绘制四个角的标识
    cv2.circle(test_image, (50, 50), 20, (255, 0, 0), -1)  # 左上角 - 蓝色
    cv2.circle(test_image, (590, 50), 20, (0, 255, 0), -1)  # 右上角 - 绿色
    cv2.circle(test_image, (50, 590), 20, (0, 0, 255), -1)  # 左下角 - 红色
    cv2.circle(test_image, (590, 590), 20, (255, 255, 0), -1)  # 右下角 - 青色
    
    # 添加文字标识
    cv2.putText(test_image, "640x640 Test Image", (200, 320), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    cv2.putText(test_image, "Center", (280, 340), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
    
    # 添加角落标识
    cv2.putText(test_image, "TL", (30, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    cv2.putText(test_image, "TR", (570, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    cv2.putText(test_image, "BL", (30, 580), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    cv2.putText(test_image, "BR", (570, 580), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    
    print("✅ 测试图像创建完成")
    
    # 测试不同的显示方式
    print("\n🖥️ 测试Live Feed显示...")
    
    # 1. 直接显示640x640
    print("1. 直接显示640x640图像")
    cv2.imshow('Live Feed - Direct 640x640', test_image)
    cv2.waitKey(2000)  # 显示2秒
    cv2.destroyWindow('Live Feed - Direct 640x640')
    
    # 2. 缩放到480x480（标准模式）
    print("2. 缩放到480x480（标准模式）")
    resized_480 = cv2.resize(test_image, (480, 480), interpolation=cv2.INTER_LINEAR)
    cv2.imshow('Live Feed - Resized 480x480', resized_480)
    cv2.waitKey(2000)  # 显示2秒
    cv2.destroyWindow('Live Feed - Resized 480x480')
    
    # 3. 缩放到320x320（AI模型输入尺寸）
    print("3. 缩放到320x320（AI模型输入尺寸）")
    resized_320 = cv2.resize(test_image, (320, 320), interpolation=cv2.INTER_LINEAR)
    cv2.imshow('Live Feed - Resized 320x320', resized_320)
    cv2.waitKey(2000)  # 显示2秒
    cv2.destroyWindow('Live Feed - Resized 320x320')
    
    # 4. 模拟主程序的显示逻辑
    print("4. 模拟主程序显示逻辑")
    display_img = test_image.copy()
    
    # 增强检测模式的显示尺寸
    target_display_size = enhanced_config.CAPTURE_SIZE  # 640
    display_height, display_width = display_img.shape[:2]
    
    print(f"原始图像尺寸: {display_width}x{display_height}")
    print(f"目标显示尺寸: {target_display_size}x{target_display_size}")
    
    if display_height != target_display_size or display_width != target_display_size:
        display_img_resized = cv2.resize(display_img, (target_display_size, target_display_size), interpolation=cv2.INTER_LINEAR)
        cv2.imshow('Live Feed - Main Program Logic', display_img_resized)
        print(f"缩放显示: {display_width}x{display_height} -> {target_display_size}x{target_display_size}")
    else:
        cv2.imshow('Live Feed - Main Program Logic', display_img)
        print(f"直接显示: {display_width}x{display_height}")
    
    print("\n按任意键继续...")
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    
    print("\n✅ Live Feed显示测试完成！")
    print("\n📋 测试结论:")
    print("1. 如果所有显示都清晰，说明Live Feed逻辑正常")
    print("2. 如果某个显示模糊，说明该缩放方式有问题")
    print("3. 640x640直接显示应该最清晰")
    print("4. 缩放后的图像可能会有轻微模糊")

if __name__ == "__main__":
    test_live_feed_display()