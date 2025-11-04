#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
准星对齐测试脚本
测试外部准星与游戏内准星的竖直坐标对齐效果
"""

import cv2
import numpy as np
import time
import pygetwindow
from config import screenShotWidth, screenShotHeight

def test_crosshair_alignment():
    """测试准星对齐效果"""
    print("=== 准星对齐测试 ===")
    print("此测试将显示外部准星位置，请对比游戏内准星位置")
    print("按 'q' 键退出测试")
    print()
    
    # 获取游戏窗口
    windows = pygetwindow.getWindowsWithTitle("VALORANT")
    if not windows:
        print("[ERROR] 未找到VALORANT游戏窗口")
        print("请确保游戏正在运行并且窗口标题包含'VALORANT'")
        return False
    
    videoGameWindow = windows[0]
    print(f"[INFO] 找到游戏窗口: {videoGameWindow.title}")
    print(f"[INFO] 窗口位置: ({videoGameWindow.left}, {videoGameWindow.top})")
    print(f"[INFO] 窗口大小: {videoGameWindow.width}x{videoGameWindow.height}")
    
    # 计算截图区域（使用修复后的逻辑）
    left = ((videoGameWindow.left + videoGameWindow.right) // 2) - (screenShotWidth // 2)
    
    # 修复后的竖直坐标计算
    window_center_y = videoGameWindow.top + (videoGameWindow.height // 2)
    top = window_center_y - (screenShotHeight // 2)
    
    right, bottom = left + screenShotWidth, top + screenShotHeight
    region = (left, top, right, bottom)
    
    print(f"[INFO] 截图区域: {region}")
    print(f"[INFO] 截图区域大小: {screenShotWidth}x{screenShotHeight}")
    
    # 计算准星位置
    crosshair_x = screenShotWidth // 2
    crosshair_y = screenShotHeight // 2
    
    print(f"[INFO] 外部准星位置: ({crosshair_x}, {crosshair_y})")
    print()
    
    # 创建测试图像
    test_img = np.zeros((screenShotHeight, screenShotWidth, 3), dtype=np.uint8)
    
    # 绘制网格线（帮助对齐）
    grid_spacing = 20
    for i in range(0, screenShotWidth, grid_spacing):
        cv2.line(test_img, (i, 0), (i, screenShotHeight), (50, 50, 50), 1)
    for i in range(0, screenShotHeight, grid_spacing):
        cv2.line(test_img, (0, i), (screenShotWidth, i), (50, 50, 50), 1)
    
    # 绘制中心准星（黄色）
    cv2.line(test_img, (crosshair_x - 20, crosshair_y), (crosshair_x + 20, crosshair_y), (0, 255, 255), 3)
    cv2.line(test_img, (crosshair_x, crosshair_y - 20), (crosshair_x, crosshair_y + 20), (0, 255, 255), 3)
    cv2.circle(test_img, (crosshair_x, crosshair_y), 3, (0, 255, 255), -1)
    
    # 添加文字说明
    cv2.putText(test_img, "EXTERNAL CROSSHAIR", (crosshair_x + 25, crosshair_y), 
               cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
    cv2.putText(test_img, f"Position: ({crosshair_x}, {crosshair_y})", 
               (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    cv2.putText(test_img, "Compare with in-game crosshair", 
               (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    cv2.putText(test_img, "Press 'q' to exit", 
               (10, screenShotHeight - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    
    # 绘制边框
    cv2.rectangle(test_img, (0, 0), (screenShotWidth-1, screenShotHeight-1), (255, 255, 255), 2)
    
    # 显示测试窗口
    cv2.namedWindow("Crosshair Alignment Test", cv2.WINDOW_NORMAL)
    cv2.resizeWindow("Crosshair Alignment Test", screenShotWidth, screenShotHeight)
    
    print("[INFO] 测试窗口已打开")
    print("[INFO] 请将此窗口移动到游戏窗口上方，对比准星位置")
    print("[INFO] 如果外部准星与游戏内准星对齐，说明修复成功")
    print()
    
    while True:
        cv2.imshow("Crosshair Alignment Test", test_img)
        
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        
        time.sleep(0.01)
    
    cv2.destroyAllWindows()
    print("[INFO] 测试结束")
    return True

def test_coordinate_calculation():
    """测试坐标计算逻辑"""
    print("\n=== 坐标计算测试 ===")
    
    # 模拟游戏窗口
    class MockWindow:
        def __init__(self, left, top, width, height):
            self.left = left
            self.top = top
            self.width = width
            self.height = height
            self.right = left + width
    
    # 测试不同窗口大小
    test_windows = [
        MockWindow(100, 100, 1920, 1080),  # 1920x1080
        MockWindow(200, 150, 2560, 1440),  # 2560x1440
        MockWindow(0, 0, 1366, 768),       # 1366x768
    ]
    
    for i, window in enumerate(test_windows):
        print(f"\n测试窗口 {i+1}: {window.width}x{window.height}")
        print(f"窗口位置: ({window.left}, {window.top})")
        
        # 原始计算方式
        old_left = ((window.left + window.right) // 2) - (screenShotWidth // 2)
        old_top = window.top + (window.height - screenShotHeight) // 2
        
        # 修复后的计算方式
        new_left = ((window.left + window.right) // 2) - (screenShotWidth // 2)
        new_window_center_y = window.top + (window.height // 2)
        new_top = new_window_center_y - (screenShotHeight // 2)
        
        print(f"原始top坐标: {old_top}")
        print(f"修复后top坐标: {new_top}")
        print(f"竖直偏移差异: {new_top - old_top}像素")
    
    print("\n[INFO] 坐标计算测试完成")

if __name__ == "__main__":
    print("准星对齐修复测试脚本")
    print("=" * 50)
    
    # 测试坐标计算
    test_coordinate_calculation()
    
    # 测试准星对齐
    input("\n按回车键开始准星对齐测试...")
    test_crosshair_alignment()
    
    print("\n测试完成！")
    print("如果外部准星与游戏内准星完美对齐，说明修复成功。")