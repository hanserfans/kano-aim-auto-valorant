#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试main.py和coordinate_system.py的兼容性
验证两种计算方法的一致性
"""

from coordinate_system import CoordinateSystem

def test_main_compatibility():
    """测试main.py和coordinate_system的兼容性"""
    print("🔧 测试main.py和coordinate_system.py的兼容性")
    print("=" * 60)
    
    # 模拟main.py的参数
    cWidth = 160  # 屏幕中心X
    cHeight = 160  # 屏幕中心Y
    
    # 模拟检测到的目标
    xMid = 200.0  # 目标X坐标
    yMid = 100.0  # 目标Y坐标
    headshot_offset = 20.0  # 头部偏移
    
    print(f"📊 测试场景:")
    print(f"  - 屏幕中心: ({cWidth}, {cHeight})")
    print(f"  - 目标位置: ({xMid}, {yMid})")
    print(f"  - 头部偏移: {headshot_offset}")
    print()
    
    # main.py的计算方法 - 从准星到目标的偏移
    main_mouseMove = [xMid - cWidth, (yMid - headshot_offset) - cHeight]
    print(f"🎯 main.py计算结果:")
    print(f"  - 鼠标移动: ({main_mouseMove[0]}, {main_mouseMove[1]})")
    print(f"  - 计算逻辑: target - crosshair")
    
    # coordinate_system的计算方法 - 从目标到准星的偏移
    coord_system = CoordinateSystem(
        detection_size=320,
        game_width=2560,
        game_height=1600,
        game_fov=103.0
    )
    
    # 计算目标头部位置
    target_head_x = xMid
    target_head_y = yMid - headshot_offset
    crosshair_x = cWidth
    crosshair_y = cHeight
    
    # 计算偏移
    offset_info = coord_system.calculate_crosshair_to_target_offset(
        target_head_x, target_head_y, crosshair_x, crosshair_y
    )
    
    # 计算鼠标移动
    coord_mouseMove = coord_system.calculate_mouse_movement(
        offset_info['angle']['h'], 
        offset_info['angle']['v'],
        target_distance_factor=1.0
    )
    
    # 为了比较，我们需要反转coordinate_system的结果，因为它计算的是相反方向
    coord_mouseMove_reversed = [-coord_mouseMove[0], -coord_mouseMove[1]]
    
    print(f"\n🧮 coordinate_system计算结果:")
    print(f"  - 目标头部位置: ({target_head_x}, {target_head_y})")
    print(f"  - 准星位置: ({crosshair_x}, {crosshair_y})")
    print(f"  - 鼠标移动: ({coord_mouseMove[0]}, {coord_mouseMove[1]})")
    print(f"  - 计算逻辑: crosshair - target")
    print(f"  - 反转后移动: ({coord_mouseMove_reversed[0]}, {coord_mouseMove_reversed[1]})")
    
    # 比较结果（使用反转后的coordinate_system结果）
    diff_x = abs(main_mouseMove[0] - coord_mouseMove_reversed[0])
    diff_y = abs(main_mouseMove[1] - coord_mouseMove_reversed[1])
    total_diff = (diff_x**2 + diff_y**2)**0.5
    
    print(f"\n📊 兼容性分析:")
    print(f"  - X轴差异: {diff_x:.1f} 像素")
    print(f"  - Y轴差异: {diff_y:.1f} 像素")
    print(f"  - 总差异: {total_diff:.1f} 像素")
    
    # 判断兼容性
    compatibility_threshold = 2.0  # 2像素差异内认为兼容
    if total_diff <= compatibility_threshold:
        print(f"  ✅ 兼容性良好！差异在 {compatibility_threshold} 像素内")
    else:
        print(f"  ❌ 兼容性问题！差异超过 {compatibility_threshold} 像素")
    
    print("\n" + "=" * 60)
    print("🔄 结论:")
    print("  - main.py使用简单的像素偏移计算")
    print("  - coordinate_system.py使用精确的角度转换")
    print("  - 两者在小角度范围内应该基本一致")
    print("  - coordinate_system.py提供更高的精度和一致性")

if __name__ == "__main__":
    test_main_compatibility()