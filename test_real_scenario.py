#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
测试实际数据流场景
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from coordinate_system import CoordinateSystem
from dynamic_tracking_system import get_aiming_system

def test_real_scenario():
    """测试实际场景的数据流"""
    print("=== 测试实际场景数据流 ===")
    
    # 模拟main_onnx.py中的数据流
    
    # 1. 原始目标数据（从检测结果）
    raw_x = 288.8
    raw_y = 145.1
    box_height = 50.0  # 假设的box高度
    headshot_mode = True
    
    print(f"1. 原始目标位置: ({raw_x}, {raw_y})")
    print(f"   目标框高度: {box_height}")
    
    # 2. 创建坐标系统（与main_onnx.py相同参数）
    coord_system = CoordinateSystem(
        detection_size=320,
        game_width=2560,
        game_height=1600,
        game_fov=103.0
    )
    
    # 3. 计算头部位置（模拟main_onnx.py中的操作）
    head_x, head_y = coord_system.calculate_target_head_position(
        raw_x, raw_y, box_height, headshot_mode
    )
    
    print(f"2. 计算后头部位置: ({head_x:.2f}, {head_y:.2f})")
    print(f"   头部偏移: Y偏移 = {head_y - raw_y:.2f}px")
    
    # 4. 准星位置（从gameSelection）
    cWidth, cHeight = 160, 160
    print(f"3. 准星位置: ({cWidth}, {cHeight})")
    
    # 5. 使用动态跟踪系统（模拟main_onnx.py中的调用）
    aiming_system = get_aiming_system()
    
    print(f"\n4. 调用 aim_at_target:")
    print(f"   head_x={head_x:.2f}, head_y={head_y:.2f}")
    print(f"   cWidth={cWidth}, cHeight={cHeight}")
    
    movement = aiming_system.aim_at_target(
        head_x, head_y, 0.8,  # confidence
        cWidth, cHeight,
        game_fov=103.0, detection_size=320,
        game_width=2560, game_height=1600
    )
    
    print(f"\n5. 最终结果:")
    if movement:
        print(f"   鼠标移动: {movement}")
    else:
        print(f"   鼠标移动: None")
    
    # 6. 手动验证计算
    print(f"\n6. 手动验证:")
    pixel_offset_x = head_x - cWidth
    pixel_offset_y = head_y - cHeight
    print(f"   像素偏移: X={pixel_offset_x:.1f}px, Y={pixel_offset_y:.1f}px")
    
    # 使用coordinate_system直接计算
    offset_info = coord_system.calculate_crosshair_to_target_offset(head_x, head_y, cWidth, cHeight)
    print(f"   角度偏移: H={offset_info['angle']['h']:.3f}°, V={offset_info['angle']['v']:.3f}°")
    
    mouse_x, mouse_y = coord_system.calculate_mouse_movement(
        offset_info['angle']['h'], 
        offset_info['angle']['v'],
        base_sensitivity=24.85
    )
    print(f"   计算移动: ({mouse_x}, {mouse_y})")

if __name__ == "__main__":
    test_real_scenario()