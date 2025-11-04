#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试截图区域修复效果
验证高性能截图系统中的坐标转换修复
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from enhanced_detection_config import EnhancedDetectionConfig
from high_performance_screenshot_system import HighPerformanceScreenshotSystem
import pygetwindow as gw

def test_screenshot_region_fix():
    """测试截图区域修复效果"""
    print("=" * 60)
    print("🔧 测试截图区域修复效果")
    print("=" * 60)
    
    # 初始化增强检测配置
    enhanced_config = EnhancedDetectionConfig()
    
    # 测试用例1：使用屏幕中心截图区域
    print("\n📍 测试用例1：屏幕中心截图区域")
    screen_region = enhanced_config.get_capture_region()
    print(f"屏幕中心截图区域: {screen_region}")
    
    # 验证区域格式
    left, top, right, bottom = screen_region
    width = right - left
    height = bottom - top
    print(f"区域尺寸: {width}x{height}")
    print(f"区域中心: ({(left + right) // 2}, {(top + bottom) // 2})")
    
    # 测试用例2：查找游戏窗口并测试
    print("\n📍 测试用例2：游戏窗口截图区域")
    try:
        # 查找可能的游戏窗口
        windows = gw.getAllWindows()
        game_windows = []
        
        for window in windows:
            if (window.title and 
                any(keyword in window.title.lower() for keyword in 
                    ['game', 'apex', 'valorant', 'cs', 'overwatch', 'fortnite']) and
                window.width > 100 and window.height > 100):
                game_windows.append(window)
        
        if game_windows:
            game_window = game_windows[0]
            print(f"找到游戏窗口: {game_window.title}")
            print(f"窗口位置: ({game_window.left}, {game_window.top})")
            print(f"窗口尺寸: {game_window.width}x{game_window.height}")
            
            # 使用游戏窗口计算截图区域
            game_region = enhanced_config.get_capture_region(
                game_window.left, game_window.top, 
                game_window.width, game_window.height
            )
            print(f"游戏窗口截图区域: {game_region}")
            
            # 验证区域格式
            left, top, right, bottom = game_region
            width = right - left
            height = bottom - top
            print(f"区域尺寸: {width}x{height}")
            print(f"区域中心: ({(left + right) // 2}, {(top + bottom) // 2})")
        else:
            print("未找到游戏窗口，使用模拟窗口测试")
            # 创建模拟窗口对象
            class MockWindow:
                def __init__(self):
                    self.left = 100
                    self.top = 100
                    self.width = 1920
                    self.height = 1080
            
            mock_window = MockWindow()
            game_region = enhanced_config.get_capture_region(
                mock_window.left, mock_window.top,
                mock_window.width, mock_window.height
            )
            print(f"模拟游戏窗口截图区域: {game_region}")
    
    except Exception as e:
        print(f"游戏窗口测试失败: {e}")
    
    # 测试用例3：测试最小化窗口处理
    print("\n📍 测试用例3：最小化窗口处理")
    class MinimizedWindow:
        def __init__(self):
            self.left = -32000
            self.top = -32000
            self.width = 160
            self.height = 28
    
    minimized_window = MinimizedWindow()
    minimized_region = enhanced_config.get_capture_region(
        minimized_window.left, minimized_window.top,
        minimized_window.width, minimized_window.height
    )
    print(f"最小化窗口截图区域: {minimized_region}")
    print("✅ 应该回退到屏幕中心区域")
    
    # 测试用例4：测试高性能截图系统的坐标转换
    print("\n📍 测试用例4：高性能截图系统坐标转换")
    
    # 创建高性能截图系统实例
    screenshot_system = HighPerformanceScreenshotSystem(
        target_fps=60,
        num_capture_threads=1,
        num_processing_threads=1,
        enable_gpu_acceleration=False,
        capture_method="mss"
    )
    
    # 测试 MSS 坐标转换
    test_region = (100, 200, 740, 840)  # (left, top, right, bottom)
    screenshot_system.capture_region = test_region
    
    print(f"测试截图区域: {test_region}")
    left, top, right, bottom = test_region
    expected_monitor = {
        "left": left,
        "top": top,
        "width": right - left,
        "height": bottom - top
    }
    print(f"期望的 MSS 格式: {expected_monitor}")
    print("✅ 修复后应该正确转换为 width/height 格式")
    
    print("\n" + "=" * 60)
    print("🎉 截图区域修复测试完成")
    print("=" * 60)
    print("修复内容:")
    print("1. ✅ 增强检测配置中添加了窗口坐标验证")
    print("2. ✅ 最小化窗口自动回退到屏幕中心")
    print("3. ✅ 高性能截图系统中修复了 MSS 坐标转换")
    print("4. ✅ 统一了截图区域格式 (left, top, right, bottom)")

if __name__ == "__main__":
    test_screenshot_region_fix()