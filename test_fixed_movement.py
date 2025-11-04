#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试修复后的鼠标移动精度
"""

import time
import win32gui
from mouse_driver.MouseMove import ghub_move, initialize_mouse, close_mouse

def get_cursor_position():
    """获取当前鼠标位置"""
    return win32gui.GetCursorPos()

def test_fixed_movement():
    """测试修复后的鼠标移动"""
    print("=== 测试修复后的G-Hub鼠标移动精度 ===\n")
    
    # 初始化鼠标
    if not initialize_mouse():
        print("❌ G-Hub鼠标初始化失败")
        return False
    
    print("✅ G-Hub鼠标初始化成功")
    time.sleep(0.5)
    
    # 获取初始位置
    initial_pos = get_cursor_position()
    print(f"初始位置: {initial_pos}")
    
    # 简单测试用例
    test_cases = [
        (10, 10, "对角移动10像素"),
        (20, 0, "向右移动20像素"),
        (0, 20, "向下移动20像素"),
        (-10, -10, "对角移动-10像素"),
    ]
    
    print("\n开始测试:")
    
    for dx, dy, description in test_cases:
        print(f"\n  测试: {description}")
        print(f"    期望移动: ({dx}, {dy})")
        
        # 记录移动前位置
        before_pos = get_cursor_position()
        
        # 执行移动
        success = ghub_move(dx, dy)
        time.sleep(0.1)  # 等待移动完成
        
        # 记录移动后位置
        after_pos = get_cursor_position()
        
        # 计算实际移动量
        actual_dx = after_pos[0] - before_pos[0]
        actual_dy = after_pos[1] - before_pos[1]
        
        print(f"    实际移动: ({actual_dx}, {actual_dy})")
        
        # 计算误差
        error_x = abs(actual_dx - dx)
        error_y = abs(actual_dy - dy)
        total_error = error_x + error_y
        
        print(f"    误差: X={error_x}, Y={error_y}, 总计={total_error}")
        
        if not success:
            print("    ❌ 移动失败")
        elif total_error <= 3:  # 允许3像素误差
            print("    ✅ 精度良好")
        else:
            print("    ⚠️ 精度需要进一步调整")
    
    close_mouse()
    print("\n=== 测试完成 ===")
    return True

if __name__ == "__main__":
    test_fixed_movement()