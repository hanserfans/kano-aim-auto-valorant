#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
测试角度计算修复
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from coordinate_system import CoordinateSystem

def test_angle_calculation():
    """测试角度计算修复"""
    print("=== 测试角度计算修复 ===")
    
    # 创建坐标系统
    coord_system = CoordinateSystem(
        detection_size=320,
        game_width=2560,
        game_height=1600,
        game_fov=103.0
    )
    
    print(f"检测图像中心: {coord_system.detection_center}")
    print(f"有效FOV: H={coord_system.effective_fov_h:.2f}°, V={coord_system.effective_fov_v:.2f}°")
    print()
    
    # 测试用例1: 用户报告的实际情况
    print("测试用例1: 用户报告的实际情况")
    target_x, target_y = 43.9, 85.3
    crosshair_x, crosshair_y = 160.0, 160.0
    
    offset_info = coord_system.calculate_crosshair_to_target_offset(target_x, target_y, crosshair_x, crosshair_y)
    
    print(f"目标位置: ({target_x}, {target_y})")
    print(f"准星位置: ({crosshair_x}, {crosshair_y})")
    print(f"像素偏移: X={offset_info['pixel']['x']:.1f}px, Y={offset_info['pixel']['y']:.1f}px")
    print(f"角度偏移: H={offset_info['angle']['h']:.3f}°, V={offset_info['angle']['v']:.3f}°")
    
    # 计算鼠标移动
    mouse_x, mouse_y = coord_system.calculate_mouse_movement(
        offset_info['angle']['h'], 
        offset_info['angle']['v'],
        base_sensitivity=24.85
    )
    print(f"计算的鼠标移动: ({mouse_x}, {mouse_y})")
    print()
    
    # 测试用例2: 目标在准星右下方
    print("测试用例2: 目标在准星右下方")
    target_x, target_y = 200.0, 200.0
    crosshair_x, crosshair_y = 160.0, 160.0
    
    offset_info = coord_system.calculate_crosshair_to_target_offset(target_x, target_y, crosshair_x, crosshair_y)
    
    print(f"目标位置: ({target_x}, {target_y})")
    print(f"准星位置: ({crosshair_x}, {crosshair_y})")
    print(f"像素偏移: X={offset_info['pixel']['x']:.1f}px, Y={offset_info['pixel']['y']:.1f}px")
    print(f"角度偏移: H={offset_info['angle']['h']:.3f}°, V={offset_info['angle']['v']:.3f}°")
    
    mouse_x, mouse_y = coord_system.calculate_mouse_movement(
        offset_info['angle']['h'], 
        offset_info['angle']['v'],
        base_sensitivity=24.85
    )
    print(f"计算的鼠标移动: ({mouse_x}, {mouse_y})")
    print()
    
    # 测试用例3: 目标在准星左上方
    print("测试用例3: 目标在准星左上方")
    target_x, target_y = 120.0, 120.0
    crosshair_x, crosshair_y = 160.0, 160.0
    
    offset_info = coord_system.calculate_crosshair_to_target_offset(target_x, target_y, crosshair_x, crosshair_y)
    
    print(f"目标位置: ({target_x}, {target_y})")
    print(f"准星位置: ({crosshair_x}, {crosshair_y})")
    print(f"像素偏移: X={offset_info['pixel']['x']:.1f}px, Y={offset_info['pixel']['y']:.1f}px")
    print(f"角度偏移: H={offset_info['angle']['h']:.3f}°, V={offset_info['angle']['v']:.3f}°")
    
    mouse_x, mouse_y = coord_system.calculate_mouse_movement(
        offset_info['angle']['h'], 
        offset_info['angle']['v'],
        base_sensitivity=24.85
    )
    print(f"计算的鼠标移动: ({mouse_x}, {mouse_y})")
    print()

if __name__ == "__main__":
    test_angle_calculation()