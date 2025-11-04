#!/usr/bin/env python3
"""
测试基于游戏窗口中心的截图区域计算
"""

import pygetwindow
from enhanced_detection_config import get_enhanced_detection_config

def test_game_window_centering():
    """测试游戏窗口居中截图区域计算"""
    print("=== 测试游戏窗口居中截图区域 ===")
    
    # 获取增强检测配置
    enhanced_config = get_enhanced_detection_config()
    
    # 查找VALORANT窗口
    try:
        windows = pygetwindow.getAllWindows()
        valorant_window = None
        
        for window in windows:
            if window.title and 'valorant' in window.title.lower():
                valorant_window = window
                break
        
        if valorant_window:
            print(f"找到VALORANT窗口: {valorant_window.title}")
            print(f"窗口位置: ({valorant_window.left}, {valorant_window.top})")
            print(f"窗口尺寸: {valorant_window.width}x{valorant_window.height}")
            print(f"窗口中心: ({(valorant_window.left + valorant_window.right)//2}, {(valorant_window.top + valorant_window.bottom)//2})")
            
            # 使用游戏窗口信息计算截图区域
            print(f"\n=== 基于游戏窗口中心的截图区域 ===")
            left, top, right, bottom = enhanced_config.get_capture_region(
                valorant_window.left,
                valorant_window.top,
                valorant_window.width,
                valorant_window.height
            )
            
            capture_width = right - left
            capture_height = bottom - top
            capture_center_x = left + capture_width // 2
            capture_center_y = top + capture_height // 2
            
            print(f"截图区域: ({left}, {top}, {right}, {bottom})")
            print(f"截图区域尺寸: {capture_width}x{capture_height}")
            print(f"截图区域中心: ({capture_center_x}, {capture_center_y})")
            
            # 比较与屏幕中心的差异
            print(f"\n=== 与屏幕中心截图区域的比较 ===")
            screen_left, screen_top, screen_right, screen_bottom = enhanced_config.get_screen_center_region()
            screen_center_x = screen_left + (screen_right - screen_left) // 2
            screen_center_y = screen_top + (screen_bottom - screen_top) // 2
            
            print(f"屏幕中心截图区域: ({screen_left}, {screen_top}, {screen_right}, {screen_bottom})")
            print(f"屏幕中心截图区域中心: ({screen_center_x}, {screen_center_y})")
            
            # 计算偏移
            offset_x = capture_center_x - screen_center_x
            offset_y = capture_center_y - screen_center_y
            print(f"截图区域中心偏移: ({offset_x}, {offset_y}) 像素")
            
            if abs(offset_x) < 5 and abs(offset_y) < 5:
                print("✅ 偏移很小，截图区域基本居中")
            else:
                print(f"⚠️ 存在明显偏移，这将修正帽子位置问题")
                
        else:
            print("❌ 未找到VALORANT窗口")
            
    except Exception as e:
        print(f"测试过程中出错: {e}")

if __name__ == "__main__":
    test_game_window_centering()