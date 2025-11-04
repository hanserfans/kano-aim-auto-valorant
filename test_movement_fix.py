#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试修复后的鼠标移动计算逻辑
验证目标是否能正确移动到准星位置(160,160)
"""

from coordinate_system import CoordinateSystem

def test_movement_fix():
    """测试修复后的移动计算"""
    print("🔧 测试修复后的鼠标移动计算逻辑")
    print("=" * 60)
    
    # 初始化坐标系统
    coord_system = CoordinateSystem(
        detection_size=320,
        game_width=2560,
        game_height=1600,
        game_fov=103.0
    )
    
    # 测试场景：用户提到的数据
    target_x = 200.0
    target_y = 100.0
    crosshair_x = 160.0
    crosshair_y = 160.0
    
    print(f"📊 测试场景:")
    print(f"  - 目标位置: ({target_x}, {target_y})")
    print(f"  - 准星位置: ({crosshair_x}, {crosshair_y})")
    print(f"  - 期望结果: 目标应该移动到准星位置 ({crosshair_x}, {crosshair_y})")
    print()
    
    # 计算偏移信息
    print("🧮 计算偏移信息...")
    offset_info = coord_system.calculate_crosshair_to_target_offset(target_x, target_y, crosshair_x, crosshair_y)
    
    print(f"\n📏 偏移信息:")
    print(f"  - 像素偏移: ({offset_info['pixel']['x']:.1f}, {offset_info['pixel']['y']:.1f})")
    print(f"  - 角度偏移: ({offset_info['angle']['h']:.3f}°, {offset_info['angle']['v']:.3f}°)")
    
    # 计算鼠标移动
    print(f"\n🖱️ 计算鼠标移动...")
    move_x, move_y = coord_system.calculate_mouse_movement(
        offset_info['angle']['h'], 
        offset_info['angle']['v'],
        target_distance_factor=1.0,
        base_sensitivity=24.85
    )
    
    print(f"\n✅ 计算结果:")
    print(f"  - 鼠标移动量: ({move_x}, {move_y})")
    
    # 验证移动后的位置
    print(f"\n🎯 移动验证:")
    print(f"  - 移动前目标位置: ({target_x}, {target_y})")
    print(f"  - 鼠标移动量: ({move_x}, {move_y})")
    print(f"  - 移动后目标位置: ({target_x + move_x}, {target_y + move_y})")
    print(f"  - 准星位置: ({crosshair_x}, {crosshair_y})")
    
    # 计算移动后的误差
    final_target_x = target_x + move_x
    final_target_y = target_y + move_y
    error_x = abs(final_target_x - crosshair_x)
    error_y = abs(final_target_y - crosshair_y)
    total_error = (error_x**2 + error_y**2)**0.5
    
    print(f"\n📊 精度分析:")
    print(f"  - X轴误差: {error_x:.1f} 像素")
    print(f"  - Y轴误差: {error_y:.1f} 像素")
    print(f"  - 总误差: {total_error:.1f} 像素")
    
    # 判断是否成功
    success_threshold = 5.0  # 5像素误差内认为成功
    if total_error <= success_threshold:
        print(f"  ✅ 移动成功！误差在 {success_threshold} 像素内")
    else:
        print(f"  ❌ 移动失败！误差超过 {success_threshold} 像素")
    
    print("\n" + "=" * 60)
    
    # 对比修复前后的结果
    print(f"🔄 修复前后对比:")
    print(f"  修复前计算（错误）:")
    print(f"    - 像素偏移: ({target_x - crosshair_x:.1f}, {target_y - crosshair_y:.1f})")
    print(f"    - 这会导致目标远离准星")
    print(f"  修复后计算（正确）:")
    print(f"    - 像素偏移: ({crosshair_x - target_x:.1f}, {crosshair_y - target_y:.1f})")
    print(f"    - 这会让目标移动到准星位置")

if __name__ == "__main__":
    test_movement_fix()