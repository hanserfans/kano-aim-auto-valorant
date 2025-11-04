#!/usr/bin/env python3
"""
测试直接像素移动方案

对比当前的角度转换方法和直接像素移动方法
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from coordinate_system import CoordinateSystem
import math

def test_direct_movement():
    """测试直接像素移动方案"""
    print("=== 🎯 直接像素移动测试 ===\n")
    
    # 初始化坐标系统
    coord_system = CoordinateSystem(
        detection_size=320,
        game_width=2560,
        game_height=1600,
        game_fov=103.0
    )
    
    # 测试场景
    test_cases = [
        {
            "name": "目标在右侧",
            "target": (180, 160),
            "crosshair": (160, 160),
            "expected": "向右移动"
        },
        {
            "name": "目标在左侧", 
            "target": (140, 160),
            "crosshair": (160, 160),
            "expected": "向左移动"
        },
        {
            "name": "目标在上方",
            "target": (160, 140),
            "crosshair": (160, 160),
            "expected": "向上移动"
        },
        {
            "name": "目标在下方",
            "target": (160, 180),
            "crosshair": (160, 160),
            "expected": "向下移动"
        },
        {
            "name": "目标在右下角",
            "target": (200, 200),
            "crosshair": (160, 160),
            "expected": "向右下移动"
        }
    ]
    
    for case in test_cases:
        print(f"📍 {case['name']}:")
        target_x, target_y = case['target']
        crosshair_x, crosshair_y = case['crosshair']
        
        print(f"   目标位置: ({target_x}, {target_y})")
        print(f"   准星位置: ({crosshair_x}, {crosshair_y})")
        
        # 方法1: 当前的角度转换方法
        offset_info = coord_system.calculate_crosshair_to_target_offset(target_x, target_y, crosshair_x, crosshair_y)
        angle_move_x, angle_move_y = coord_system.calculate_mouse_movement(
            offset_info['angle']['h'], 
            offset_info['angle']['v'],
            target_distance_factor=1.0,
            base_sensitivity=25.0
        )
        
        # 方法2: 直接像素移动方法
        pixel_offset_x = target_x - crosshair_x
        pixel_offset_y = target_y - crosshair_y
        
        # 简单的缩放系数（可以根据实际效果调整）
        scale_factor = 1.2  # 这个系数需要根据实际游戏效果调整
        direct_move_x = int(pixel_offset_x * scale_factor)
        direct_move_y = int(pixel_offset_y * scale_factor)
        
        print(f"   像素偏移: ({pixel_offset_x}, {pixel_offset_y})")
        print(f"   角度方法移动: ({angle_move_x}, {angle_move_y})")
        print(f"   直接方法移动: ({direct_move_x}, {direct_move_y})")
        print(f"   预期结果: {case['expected']}")
        
        # 验证方向是否正确
        direct_correct = True
        if pixel_offset_x > 0 and direct_move_x <= 0:
            direct_correct = False
        if pixel_offset_x < 0 and direct_move_x >= 0:
            direct_correct = False
        if pixel_offset_y > 0 and direct_move_y <= 0:
            direct_correct = False
        if pixel_offset_y < 0 and direct_move_y >= 0:
            direct_correct = False
            
        angle_correct = True
        if pixel_offset_x > 0 and angle_move_x <= 0:
            angle_correct = False
        if pixel_offset_x < 0 and angle_move_x >= 0:
            angle_correct = False
        if pixel_offset_y > 0 and angle_move_y <= 0:
            angle_correct = False
        if pixel_offset_y < 0 and angle_move_y >= 0:
            angle_correct = False
        
        print(f"   直接方法方向: {'✅ 正确' if direct_correct else '❌ 错误'}")
        print(f"   角度方法方向: {'✅ 正确' if angle_correct else '❌ 错误'}")
        print()

def test_direct_movement_with_scaling():
    """测试带有智能缩放的直接移动"""
    print("=== 🎯 智能缩放直接移动测试 ===\n")
    
    def calculate_direct_movement(target_x, target_y, crosshair_x, crosshair_y, 
                                detection_size=320, game_width=2560, game_height=1600):
        """计算直接像素移动（带智能缩放）"""
        
        # 计算像素偏移
        pixel_offset_x = target_x - crosshair_x
        pixel_offset_y = target_y - crosshair_y
        
        # 计算距离
        distance = math.sqrt(pixel_offset_x**2 + pixel_offset_y**2)
        
        # 基础缩放系数（根据检测图像到游戏窗口的比例）
        base_scale_x = game_width / detection_size  # 2560/320 = 8.0
        base_scale_y = game_height / detection_size  # 1600/320 = 5.0
        
        # 距离调整系数（距离越远，移动幅度相对减小）
        if distance > 0:
            distance_factor = min(1.0, 50.0 / distance)  # 距离超过50像素时开始衰减
        else:
            distance_factor = 1.0
        
        # 最终缩放系数
        final_scale_x = base_scale_x * distance_factor * 0.1  # 0.1是微调系数
        final_scale_y = base_scale_y * distance_factor * 0.1
        
        # 计算最终移动量
        move_x = int(pixel_offset_x * final_scale_x)
        move_y = int(pixel_offset_y * final_scale_y)
        
        return move_x, move_y, distance, distance_factor
    
    # 测试不同距离的目标
    test_cases = [
        {"name": "近距离目标", "target": (170, 170), "crosshair": (160, 160)},
        {"name": "中距离目标", "target": (200, 200), "crosshair": (160, 160)},
        {"name": "远距离目标", "target": (250, 250), "crosshair": (160, 160)},
        {"name": "极远距离目标", "target": (300, 300), "crosshair": (160, 160)},
    ]
    
    for case in test_cases:
        print(f"📍 {case['name']}:")
        target_x, target_y = case['target']
        crosshair_x, crosshair_y = case['crosshair']
        
        move_x, move_y, distance, distance_factor = calculate_direct_movement(
            target_x, target_y, crosshair_x, crosshair_y
        )
        
        print(f"   目标位置: ({target_x}, {target_y})")
        print(f"   准星位置: ({crosshair_x}, {crosshair_y})")
        print(f"   像素距离: {distance:.1f}px")
        print(f"   距离系数: {distance_factor:.3f}")
        print(f"   计算移动: ({move_x}, {move_y})")
        print()

def compare_methods():
    """对比两种方法的性能"""
    print("=== ⚡ 性能对比 ===\n")
    
    import time
    
    coord_system = CoordinateSystem()
    
    # 测试数据
    target_x, target_y = 200, 180
    crosshair_x, crosshair_y = 160, 160
    
    # 测试角度方法性能
    start_time = time.time()
    for _ in range(1000):
        offset_info = coord_system.calculate_crosshair_to_target_offset(target_x, target_y, crosshair_x, crosshair_y)
        angle_move_x, angle_move_y = coord_system.calculate_mouse_movement(
            offset_info['angle']['h'], offset_info['angle']['v']
        )
    angle_time = time.time() - start_time
    
    # 测试直接方法性能
    start_time = time.time()
    for _ in range(1000):
        pixel_offset_x = target_x - crosshair_x
        pixel_offset_y = target_y - crosshair_y
        direct_move_x = int(pixel_offset_x * 1.2)
        direct_move_y = int(pixel_offset_y * 1.2)
    direct_time = time.time() - start_time
    
    print(f"角度转换方法: {angle_time:.4f}秒 (1000次)")
    print(f"直接移动方法: {direct_time:.4f}秒 (1000次)")
    print(f"性能提升: {angle_time/direct_time:.1f}倍")
    print()

if __name__ == "__main__":
    test_direct_movement()
    test_direct_movement_with_scaling()
    compare_methods()
    
    print("🎯 结论:")
    print("1. 直接像素移动方法更简单、更快")
    print("2. 需要合适的缩放系数来匹配游戏敏感度")
    print("3. 可以根据距离动态调整移动幅度")
    print("4. 避免了复杂的角度转换误差累积")