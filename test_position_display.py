#!/usr/bin/env python3
"""
实时位置显示功能测试脚本
测试鼠标位置、准星位置和目标头部位置的显示功能
"""

import cv2
import numpy as np
import win32api
import time
from config import centerOfScreen

def test_position_display():
    """测试位置显示功能"""
    print("=== 实时位置显示功能测试 ===")
    
    # 创建一个测试窗口
    window_name = "Position Display Test"
    
    # 创建一个黑色背景图像
    img_width, img_height = 800, 600
    
    print("测试说明:")
    print("1. 移动鼠标查看实时位置显示")
    print("2. 黄色十字标记为准星位置")
    print("3. 青色文字显示鼠标坐标")
    print("4. 黄色文字显示准星坐标")
    print("5. 按 'q' 键退出测试")
    print("6. 按 's' 键模拟目标检测")
    print()
    
    simulate_target = False
    target_x, target_y = 400, 300  # 模拟目标位置
    
    while True:
        # 创建黑色背景
        img = np.zeros((img_height, img_width, 3), dtype=np.uint8)
        
        # 获取当前鼠标位置
        mouse_x, mouse_y = win32api.GetCursorPos()
        
        # 获取准星位置
        crosshair_x = 320 // 2  # screenShotWidth // 2
        crosshair_y = 320 // 2  # screenShotHeight // 2
        
        # 显示位置信息
        info_y_offset = 30
        
        # 显示鼠标位置（青色）
        cv2.putText(img, f"Mouse: ({mouse_x}, {mouse_y})", 
                   (10, info_y_offset), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        
        # 显示准星位置（黄色）
        cv2.putText(img, f"Crosshair: ({crosshair_x}, {crosshair_y})", 
                   (10, info_y_offset + 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
        
        # 在图像中心画准星标记
        center_x = img_width // 2
        center_y = img_height // 2
        cv2.line(img, (center_x - 20, center_y), (center_x + 20, center_y), (255, 255, 0), 2)
        cv2.line(img, (center_x, center_y - 20), (center_x, center_y + 20), (255, 255, 0), 2)
        cv2.putText(img, "CROSSHAIR", (center_x + 25, center_y), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 2)
        
        # 如果模拟目标检测
        if simulate_target:
            # 显示目标头部位置（绿色）
            cv2.putText(img, f"Target Head: ({target_x}, {target_y})", 
                       (10, info_y_offset + 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            
            # 计算鼠标到目标头部的偏差
            offset_x = target_x - mouse_x
            offset_y = target_y - mouse_y
            distance = int((offset_x**2 + offset_y**2)**0.5)
            
            # 显示偏差信息（紫色）
            cv2.putText(img, f"Offset: ({offset_x}, {offset_y}) Dist: {distance}px", 
                       (10, info_y_offset + 90), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 255), 2)
            
            # 在图像上画出目标头部位置的标记
            # 将屏幕坐标转换为图像坐标（简化处理）
            img_target_x = target_x % img_width
            img_target_y = target_y % img_height
            cv2.circle(img, (img_target_x, img_target_y), 8, (0, 255, 0), -1)
            cv2.putText(img, "HEAD", (img_target_x + 15, img_target_y), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
            
            # 画一个模拟的边界框
            box_size = 50
            cv2.rectangle(img, 
                         (img_target_x - box_size, img_target_y - box_size),
                         (img_target_x + box_size, img_target_y + box_size),
                         (0, 255, 0), 2)
            cv2.putText(img, "Human: 95.6%", 
                       (img_target_x - box_size, img_target_y - box_size - 10),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        
        # 显示操作提示
        cv2.putText(img, "Press 'q' to quit, 's' to simulate target", 
                   (10, img_height - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        # 显示图像
        cv2.imshow(window_name, img)
        
        # 处理按键
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            print("退出测试")
            break
        elif key == ord('s'):
            simulate_target = not simulate_target
            if simulate_target:
                print("开始模拟目标检测")
            else:
                print("停止模拟目标检测")
        
        # 控制帧率
        time.sleep(0.033)  # 约30fps
    
    cv2.destroyAllWindows()
    print("测试完成")

def test_config_values():
    """测试配置值"""
    print("=== 配置值测试 ===")
    print(f"屏幕中心位置 (centerOfScreen): {centerOfScreen}")
    
    # 获取当前鼠标位置
    mouse_x, mouse_y = win32api.GetCursorPos()
    print(f"当前鼠标位置: ({mouse_x}, {mouse_y})")
    
    # 计算鼠标到屏幕中心的距离
    screen_center_x = 320 // 2  # screenShotWidth // 2
    screen_center_y = 320 // 2  # screenShotHeight // 2
    offset_x = screen_center_x - mouse_x
    offset_y = screen_center_y - mouse_y
    distance = int((offset_x**2 + offset_y**2)**0.5)
    print(f"鼠标到屏幕中心的偏差: ({offset_x}, {offset_y}), 距离: {distance}px")
    print()

if __name__ == "__main__":
    try:
        test_config_values()
        test_position_display()
    except Exception as e:
        print(f"测试过程中发生错误: {e}")
        import traceback
        traceback.print_exc()