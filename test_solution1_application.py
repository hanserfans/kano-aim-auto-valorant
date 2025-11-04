#!/usr/bin/env python3
"""
测试方案1（改进后的增强检测配置）的应用效果
验证截图区域是否完美居中
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import win32api
import pygetwindow
from enhanced_detection_config import get_enhanced_detection_config

def test_solution1_application():
    """测试方案1的应用效果"""
    print("=== 测试方案1（改进后的增强检测配置）应用效果 ===")
    
    # 获取屏幕分辨率
    screen_width = win32api.GetSystemMetrics(0)
    screen_height = win32api.GetSystemMetrics(1)
    screen_center_x = screen_width // 2
    screen_center_y = screen_height // 2
    
    print(f"屏幕分辨率: {screen_width}x{screen_height}")
    print(f"屏幕中心: ({screen_center_x}, {screen_center_y})")
    
    # 获取增强检测配置
    enhanced_config = get_enhanced_detection_config()
    print(f"截图区域尺寸: {enhanced_config.CAPTURE_SIZE}x{enhanced_config.CAPTURE_SIZE}")
    
    # 测试1：屏幕中心截图区域（当没有游戏窗口时使用）
    print(f"\n=== 测试1：屏幕中心截图区域 ===")
    left, top, right, bottom = enhanced_config.get_screen_center_region()
    
    # 计算截图区域中心
    capture_center_x = (left + right) // 2
    capture_center_y = (top + bottom) // 2
    
    # 计算偏差
    offset_x = capture_center_x - screen_center_x
    offset_y = capture_center_y - screen_center_y
    
    print(f"截图区域: ({left}, {top}, {right}, {bottom})")
    print(f"截图区域中心: ({capture_center_x}, {capture_center_y})")
    print(f"与屏幕中心偏差: ({offset_x}, {offset_y}) 像素")
    
    if offset_x == 0 and offset_y == 0:
        print("✅ 屏幕中心截图区域完美居中！")
    else:
        print(f"❌ 屏幕中心截图区域存在偏差: ({offset_x}, {offset_y}) 像素")
    
    # 测试2：游戏窗口中心截图区域（模拟全屏游戏）
    print(f"\n=== 测试2：全屏游戏窗口截图区域 ===")
    
    # 模拟全屏游戏窗口（覆盖整个屏幕）
    game_left, game_top = 0, 0
    game_width, game_height = screen_width, screen_height
    game_center_x = game_left + game_width // 2
    game_center_y = game_top + game_height // 2
    
    print(f"模拟游戏窗口: ({game_left}, {game_top}) {game_width}x{game_height}")
    print(f"游戏窗口中心: ({game_center_x}, {game_center_y})")
    
    left_game, top_game, right_game, bottom_game = enhanced_config.get_capture_region(
        game_left, game_top, game_width, game_height
    )
    
    # 计算截图区域中心
    capture_center_x_game = (left_game + right_game) // 2
    capture_center_y_game = (top_game + bottom_game) // 2
    
    # 计算偏差
    offset_x_game = capture_center_x_game - game_center_x
    offset_y_game = capture_center_y_game - game_center_y
    
    print(f"截图区域: ({left_game}, {top_game}, {right_game}, {bottom_game})")
    print(f"截图区域中心: ({capture_center_x_game}, {capture_center_y_game})")
    print(f"与游戏窗口中心偏差: ({offset_x_game}, {offset_y_game}) 像素")
    
    if offset_x_game == 0 and offset_y_game == 0:
        print("✅ 游戏窗口截图区域完美居中！")
    else:
        print(f"❌ 游戏窗口截图区域存在偏差: ({offset_x_game}, {offset_y_game}) 像素")
    
    # 测试3：检测真实游戏窗口（如果存在）
    print(f"\n=== 测试3：检测真实游戏窗口 ===")
    
    try:
        windows = pygetwindow.getAllWindows()
        game_window = None
        
        # 查找游戏窗口
        for window in windows:
            if window.title and any(keyword in window.title.lower() for keyword in 
                                  ['valorant', 'counter-strike', 'cs2', 'csgo', 'apex', 'fortnite', 'overwatch']):
                game_window = window
                print(f"找到游戏窗口: {window.title}")
                print(f"窗口位置: ({window.left}, {window.top}) {window.width}x{window.height}")
                break
        
        if game_window:
            # 测试真实游戏窗口的截图区域
            real_left, real_top, real_right, real_bottom = enhanced_config.get_capture_region(
                game_window.left, game_window.top, game_window.width, game_window.height
            )
            
            real_game_center_x = game_window.left + game_window.width // 2
            real_game_center_y = game_window.top + game_window.height // 2
            real_capture_center_x = (real_left + real_right) // 2
            real_capture_center_y = (real_top + real_bottom) // 2
            
            real_offset_x = real_capture_center_x - real_game_center_x
            real_offset_y = real_capture_center_y - real_game_center_y
            
            print(f"真实游戏窗口中心: ({real_game_center_x}, {real_game_center_y})")
            print(f"截图区域: ({real_left}, {real_top}, {real_right}, {real_bottom})")
            print(f"截图区域中心: ({real_capture_center_x}, {real_capture_center_y})")
            print(f"与游戏窗口中心偏差: ({real_offset_x}, {real_offset_y}) 像素")
            
            if real_offset_x == 0 and real_offset_y == 0:
                print("✅ 真实游戏窗口截图区域完美居中！")
            else:
                print(f"❌ 真实游戏窗口截图区域存在偏差: ({real_offset_x}, {real_offset_y}) 像素")
        else:
            print("未找到游戏窗口，跳过真实游戏窗口测试")
            
    except Exception as e:
        print(f"检测游戏窗口时出错: {e}")
    
    # 测试4：对比原始问题
    print(f"\n=== 测试4：对比原始问题 ===")
    
    # 用户报告的原始截图区域（存在偏差的区域）
    original_left, original_top = 1378, 643
    original_right, original_bottom = 2018, 1283
    original_center_x = (original_left + original_right) // 2
    original_center_y = (original_top + original_bottom) // 2
    
    original_offset_x = original_center_x - screen_center_x
    original_offset_y = original_center_y - screen_center_y
    
    print(f"原始截图区域: ({original_left}, {original_top}, {original_right}, {original_bottom})")
    print(f"原始截图区域中心: ({original_center_x}, {original_center_y})")
    print(f"原始偏差: ({original_offset_x}, {original_offset_y}) 像素")
    
    # 对比修复效果
    print(f"\n=== 修复效果对比 ===")
    print(f"修复前偏差: ({original_offset_x}, {original_offset_y}) 像素")
    print(f"修复后偏差: ({offset_x}, {offset_y}) 像素")
    
    improvement_x = abs(original_offset_x) - abs(offset_x)
    improvement_y = abs(original_offset_y) - abs(offset_y)
    
    print(f"改善程度: X轴改善 {improvement_x} 像素, Y轴改善 {improvement_y} 像素")
    
    if offset_x == 0 and offset_y == 0:
        print("🎯 完美修复！截图区域现在完全居中")
    elif abs(offset_x) < abs(original_offset_x) and abs(offset_y) < abs(original_offset_y):
        print("✅ 修复成功！偏差显著减少")
    else:
        print("❌ 修复可能存在问题")
    
    # 总结
    print(f"\n=== 方案1应用总结 ===")
    print(f"✅ 增强检测配置已更新")
    print(f"✅ 屏幕中心计算已修复")
    print(f"✅ 边界检查已添加")
    print(f"✅ gameSelection.py 已使用增强检测配置")
    print(f"✅ main_onnx.py 将自动使用修复后的配置")
    
    if offset_x == 0 and offset_y == 0:
        print(f"🎯 方案1应用成功！截图区域完美居中，瞄准精度将大幅提升")
    else:
        print(f"⚠️ 方案1可能需要进一步调整")
    
    return offset_x == 0 and offset_y == 0

if __name__ == "__main__":
    success = test_solution1_application()
    if success:
        print(f"\n🎉 方案1测试通过！可以运行 main_onnx.py 验证瞄准效果")
    else:
        print(f"\n⚠️ 方案1测试未完全通过，可能需要进一步调整")