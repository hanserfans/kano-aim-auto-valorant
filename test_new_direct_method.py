#!/usr/bin/env python3
"""
测试新的直接像素移动方法
验证修改后的main_onnx.py逻辑
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from coordinate_system import get_coordinate_system

def test_direct_movement_scenarios():
    """测试各种场景下的直接移动效果"""
    print("🎯 测试新的直接像素移动方法")
    print("=" * 50)
    
    # 初始化坐标系统
    coord_system = get_coordinate_system(
        detection_size=320,
        game_width=2560, 
        game_height=1600,
        game_fov=103.0
    )
    
    # 测试场景
    test_cases = [
        {
            "name": "近距离目标 - 右上",
            "target_head": (180, 140),
            "crosshair": (160, 160),
            "expected": "小幅向右上移动"
        },
        {
            "name": "中距离目标 - 左下", 
            "target_head": (120, 200),
            "crosshair": (160, 160),
            "expected": "中幅向左下移动"
        },
        {
            "name": "远距离目标 - 右下",
            "target_head": (250, 250),
            "crosshair": (160, 160), 
            "expected": "大幅向右下移动（有缩放）"
        },
        {
            "name": "极近目标 - 左上",
            "target_head": (150, 150),
            "crosshair": (160, 160),
            "expected": "微小向左上移动"
        }
    ]
    
    for i, case in enumerate(test_cases, 1):
        print(f"\n📍 测试 {i}: {case['name']}")
        print(f"   目标头部: {case['target_head']}")
        print(f"   准星位置: {case['crosshair']}")
        print(f"   预期效果: {case['expected']}")
        
        # 计算偏移信息
        offset_info = coord_system.calculate_crosshair_to_target_offset(
            case['target_head'][0], case['target_head'][1],
            case['crosshair'][0], case['crosshair'][1]
        )
        
        # 模拟距离系数（基于偏移距离）
        distance = offset_info['pixel']['distance']
        if distance > 80:
            target_distance_factor = 0.8  # 远距离
        elif distance > 40:
            target_distance_factor = 0.9  # 中距离
        else:
            target_distance_factor = 1.0  # 近距离
        
        # 使用新的直接移动方法
        mouse_x, mouse_y = coord_system.calculate_mouse_movement_direct(
            offset_info['pixel']['x'],
            offset_info['pixel']['y'],
            target_distance_factor,
            base_scaling=1.0
        )
        
        print(f"   ✅ 鼠标移动: ({mouse_x}, {mouse_y})")
        print(f"   📏 偏移距离: {distance:.1f}px")
        print(f"   🎚️ 距离系数: {target_distance_factor:.1f}")

def compare_methods():
    """对比新旧方法的差异"""
    print("\n" + "=" * 50)
    print("🔄 新旧方法对比测试")
    print("=" * 50)
    
    coord_system = get_coordinate_system()
    
    # 测试用例
    target_head = (200, 180)
    crosshair = (160, 160)
    
    print(f"测试场景: 目标({target_head[0]}, {target_head[1]}) vs 准星({crosshair[0]}, {crosshair[1]})")
    
    # 计算偏移信息
    offset_info = coord_system.calculate_crosshair_to_target_offset(
        target_head[0], target_head[1], crosshair[0], crosshair[1]
    )
    
    target_distance_factor = 1.0
    
    print(f"\n📊 偏移信息:")
    print(f"   像素偏移: ({offset_info['pixel']['x']:.1f}, {offset_info['pixel']['y']:.1f})")
    print(f"   角度偏移: ({offset_info['angle']['h']:.3f}°, {offset_info['angle']['v']:.3f}°)")
    print(f"   偏移距离: {offset_info['pixel']['distance']:.1f}px")
    
    # 旧方法（角度转换）
    print(f"\n🔄 旧方法（角度转换）:")
    old_mouse_x, old_mouse_y = coord_system.calculate_mouse_movement(
        offset_info['angle']['h'],
        offset_info['angle']['v'], 
        target_distance_factor,
        base_sensitivity=24.85
    )
    
    # 新方法（直接移动）
    print(f"\n⚡ 新方法（直接移动）:")
    new_mouse_x, new_mouse_y = coord_system.calculate_mouse_movement_direct(
        offset_info['pixel']['x'],
        offset_info['pixel']['y'],
        target_distance_factor,
        base_scaling=1.0
    )
    
    print(f"\n📈 结果对比:")
    print(f"   旧方法移动: ({old_mouse_x}, {old_mouse_y})")
    print(f"   新方法移动: ({new_mouse_x}, {new_mouse_y})")
    print(f"   差异: ({new_mouse_x - old_mouse_x}, {new_mouse_y - old_mouse_y})")
    
    # 计算相似度
    old_distance = (old_mouse_x**2 + old_mouse_y**2)**0.5
    new_distance = (new_mouse_x**2 + new_mouse_y**2)**0.5
    similarity = min(old_distance, new_distance) / max(old_distance, new_distance) * 100
    
    print(f"   移动距离: 旧={old_distance:.1f}px, 新={new_distance:.1f}px")
    print(f"   相似度: {similarity:.1f}%")

if __name__ == "__main__":
    test_direct_movement_scenarios()
    compare_methods()
    
    print(f"\n🎉 测试完成！")
    print(f"💡 新的直接移动方法已经集成到 main_onnx.py 中")
    print(f"🚀 现在可以运行游戏测试实际效果了！")