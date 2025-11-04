#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
测试当前角度计算是否正确
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from coordinate_system import CoordinateSystem

def test_current_calculation():
    """测试当前的角度计算"""
    print("=== 测试当前角度计算 ===")
    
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
    
    # 使用终端输出的实际数据
    print("使用终端输出的实际数据:")
    target_x, target_y = 288.8, 145.1
    crosshair_x, crosshair_y = 160.0, 160.0
    
    print(f"目标位置: ({target_x}, {target_y})")
    print(f"准星位置: ({crosshair_x}, {crosshair_y})")
    
    # 手动计算像素偏移
    pixel_offset_x = target_x - crosshair_x
    pixel_offset_y = target_y - crosshair_y
    print(f"手动计算像素偏移: X={pixel_offset_x}px, Y={pixel_offset_y}px")
    
    # 使用coordinate_system计算
    offset_info = coord_system.calculate_crosshair_to_target_offset(target_x, target_y, crosshair_x, crosshair_y)
    
    print(f"系统计算像素偏移: X={offset_info['pixel']['x']:.1f}px, Y={offset_info['pixel']['y']:.1f}px")
    print(f"系统计算角度偏移: H={offset_info['angle']['h']:.3f}°, V={offset_info['angle']['v']:.3f}°")
    
    # 手动验证角度计算
    norm_offset_x = pixel_offset_x / coord_system.detection_center
    norm_offset_y = pixel_offset_y / coord_system.detection_center
    
    manual_angle_h = norm_offset_x * (coord_system.effective_fov_h / 2)
    manual_angle_v = norm_offset_y * (coord_system.effective_fov_v / 2)
    
    print(f"手动计算归一化偏移: X={norm_offset_x:.6f}, Y={norm_offset_y:.6f}")
    print(f"手动计算角度偏移: H={manual_angle_h:.3f}°, V={manual_angle_v:.3f}°")
    
    # 计算鼠标移动
    mouse_x, mouse_y = coord_system.calculate_mouse_movement(
        offset_info['angle']['h'], 
        offset_info['angle']['v'],
        base_sensitivity=24.85
    )
    print(f"计算的鼠标移动: ({mouse_x}, {mouse_y})")
    
    # 验证：鼠标移动应该接近像素偏移
    print(f"像素偏移: ({pixel_offset_x:.1f}, {pixel_offset_y:.1f})")
    print(f"鼠标移动: ({mouse_x}, {mouse_y})")
    print(f"差异: X={abs(pixel_offset_x - mouse_x):.1f}px, Y={abs(pixel_offset_y - mouse_y):.1f}px")

if __name__ == "__main__":
    test_current_calculation()