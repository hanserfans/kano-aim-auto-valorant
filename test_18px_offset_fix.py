#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试18像素偏移修复效果
"""

from config import screenShotWidth, screenShotHeight

def test_offset_calculation():
    """测试偏移计算效果"""
    print("=== 18像素偏移修复测试 ===")
    print(f"截图区域大小: {screenShotWidth}x{screenShotHeight}")
    print()
    
    # 模拟游戏窗口
    class MockWindow:
        def __init__(self, left, top, width, height):
            self.left = left
            self.top = top
            self.width = width
            self.height = height
            self.right = left + width
    
    # 测试窗口
    window = MockWindow(100, 100, 1920, 1080)
    
    print(f"测试窗口: 1920x1080")
    print(f"窗口位置: ({window.left}, {window.top})")
    print()
    
    # 原始计算（修复前）
    old_left = ((window.left + window.right) // 2) - (screenShotWidth // 2)
    old_top = window.top + (window.height - screenShotHeight) // 2
    
    # 第一次修复后的计算
    first_fix_left = ((window.left + window.right) // 2) - (screenShotWidth // 2)
    first_fix_window_center_y = window.top + (window.height // 2)
    first_fix_top = first_fix_window_center_y - (screenShotHeight // 2)
    
    # 最新修复：添加18像素向下偏移
    final_left = ((window.left + window.right) // 2) - (screenShotWidth // 2)
    final_window_center_y = window.top + (window.height // 2)
    final_top = final_window_center_y - (screenShotHeight // 2) + 18
    
    print("坐标计算对比:")
    print(f"  原始方法 top坐标: {old_top}")
    print(f"  第一次修复 top坐标: {first_fix_top}")
    print(f"  最终修复 top坐标: {final_top}")
    print()
    
    print("偏移量分析:")
    first_offset = first_fix_top - old_top
    final_offset = final_top - first_fix_top
    total_offset = final_top - old_top
    
    print(f"  第一次修复偏移: {first_offset}像素")
    print(f"  18像素补偿偏移: {final_offset}像素")
    print(f"  总偏移量: {total_offset}像素")
    print()
    
    # 计算截图区域中心
    old_center_y = old_top + (screenShotHeight // 2)
    first_fix_center_y = first_fix_top + (screenShotHeight // 2)
    final_center_y = final_top + (screenShotHeight // 2)
    
    # 计算游戏窗口真实中心
    game_window_center_y = window.top + (window.height // 2)
    
    print("中心点对齐分析:")
    print(f"  游戏窗口真实中心Y: {game_window_center_y}")
    print(f"  原始截图区域中心Y: {old_center_y}")
    print(f"  第一次修复截图区域中心Y: {first_fix_center_y}")
    print(f"  最终修复截图区域中心Y: {final_center_y}")
    print()
    
    print("与游戏窗口中心的偏差:")
    old_deviation = old_center_y - game_window_center_y
    first_fix_deviation = first_fix_center_y - game_window_center_y
    final_deviation = final_center_y - game_window_center_y
    
    print(f"  原始方法偏差: {old_deviation}像素")
    print(f"  第一次修复偏差: {first_fix_deviation}像素")
    print(f"  最终修复偏差: {final_deviation}像素")
    print()
    
    print("=== 修复效果总结 ===")
    print("问题描述: 外部准星比游戏内准星高18像素")
    print("解决方案: 在截图区域top坐标计算中添加+18像素向下偏移")
    print("预期效果: 外部准星现在应该与游戏内准星完美对齐")
    print()
    print("✓ 18像素偏移修复已应用到gameSelection.py")
    print("✓ 请重新启动瞄准程序测试对齐效果")

if __name__ == "__main__":
    test_offset_calculation()