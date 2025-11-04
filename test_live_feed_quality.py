#!/usr/bin/env python3
"""
Live Feed显示质量测试脚本
验证Live Feed窗口的实际显示效果和分辨率
"""

import cv2
import numpy as np
from enhanced_detection_config import EnhancedDetectionConfig

def test_live_feed_quality():
    """测试Live Feed显示质量"""
    print("=== Live Feed显示质量测试 ===")
    
    # 初始化增强检测配置
    enhanced_config = EnhancedDetectionConfig()
    print(f"CAPTURE_SIZE: {enhanced_config.CAPTURE_SIZE}")
    
    # 创建一个640x640的测试图像，包含清晰的网格和文字
    img_size = enhanced_config.CAPTURE_SIZE
    test_img = np.zeros((img_size, img_size, 3), dtype=np.uint8)
    
    # 绘制网格背景
    grid_size = 40
    for i in range(0, img_size, grid_size):
        cv2.line(test_img, (i, 0), (i, img_size), (50, 50, 50), 1)
        cv2.line(test_img, (0, i), (img_size, i), (50, 50, 50), 1)
    
    # 绘制中心准星
    center_x, center_y = img_size // 2, img_size // 2
    cv2.line(test_img, (center_x - 20, center_y), (center_x + 20, center_y), (0, 255, 0), 2)
    cv2.line(test_img, (center_x, center_y - 20), (center_x, center_y + 20), (0, 255, 0), 2)
    cv2.circle(test_img, (center_x, center_y), 5, (0, 255, 0), -1)
    
    # 添加分辨率信息
    cv2.putText(test_img, f"Resolution: {img_size}x{img_size}", 
               (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    cv2.putText(test_img, "Live Feed Quality Test", 
               (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
    cv2.putText(test_img, f"Center: ({center_x}, {center_y})", 
               (10, 110), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 0, 255), 2)
    
    # 添加像素级细节测试
    for i in range(10):
        y_pos = 150 + i * 15
        cv2.putText(test_img, f"Line {i+1}: Pixel precision test", 
                   (10, y_pos), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    
    # 绘制角落标记
    corner_size = 50
    # 左上角
    cv2.rectangle(test_img, (0, 0), (corner_size, corner_size), (255, 0, 0), 2)
    cv2.putText(test_img, "TL", (5, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)
    
    # 右上角
    cv2.rectangle(test_img, (img_size - corner_size, 0), (img_size, corner_size), (0, 255, 0), 2)
    cv2.putText(test_img, "TR", (img_size - 35, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    
    # 左下角
    cv2.rectangle(test_img, (0, img_size - corner_size), (corner_size, img_size), (0, 0, 255), 2)
    cv2.putText(test_img, "BL", (5, img_size - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
    
    # 右下角
    cv2.rectangle(test_img, (img_size - corner_size, img_size - corner_size), (img_size, img_size), (255, 255, 0), 2)
    cv2.putText(test_img, "BR", (img_size - 35, img_size - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
    
    print(f"测试图像尺寸: {test_img.shape[1]}x{test_img.shape[0]}")
    print(f"图像数据类型: {test_img.dtype}")
    print(f"图像通道数: {test_img.shape[2]}")
    
    # 显示测试图像
    print("\n显示Live Feed质量测试窗口...")
    print("请观察:")
    print("1. 窗口标题栏是否显示正确的尺寸")
    print("2. 网格线是否清晰")
    print("3. 文字是否锐利")
    print("4. 准星是否精确居中")
    print("5. 角落标记是否完整显示")
    print("\n按任意键退出...")
    
    # 创建窗口并设置属性
    window_name = 'Live Feed Quality Test'
    cv2.namedWindow(window_name, cv2.WINDOW_AUTOSIZE)
    
    # 显示图像
    cv2.imshow(window_name, test_img)
    
    # 等待按键
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    
    print("测试完成！")

if __name__ == "__main__":
    test_live_feed_quality()