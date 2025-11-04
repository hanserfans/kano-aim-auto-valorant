#!/usr/bin/env python3
"""
DPI移动速度测试脚本
测试优化后的移动步长和速度
"""

import time
import math
from non_blocking_smooth_movement import NonBlockingSmoothMovement

def mock_move_function(x: float, y: float) -> bool:
    """模拟移动函数，打印移动信息"""
    # 模拟硬件限制：clamp到-128到127
    x_clamped = max(-128, min(127, int(x)))
    y_clamped = max(-128, min(127, int(y)))
    
    distance = math.sqrt(x_clamped * x_clamped + y_clamped * y_clamped)
    print(f"  移动: ({x_clamped:3d}, {y_clamped:3d}) 距离: {distance:6.1f}像素")
    return True

def test_movement_efficiency():
    """测试移动效率"""
    print("🎯 DPI移动速度优化测试")
    print("=" * 50)
    
    smooth_mover = NonBlockingSmoothMovement(mock_move_function)
    
    # 测试用例：不同距离的移动
    test_cases = [
        (100, 0, "短距离水平移动"),
        (127, 0, "硬件上限水平移动"),
        (200, 0, "中距离水平移动"),
        (300, 200, "长距离对角移动"),
        (500, 300, "超长距离移动"),
    ]
    
    for dx, dy, description in test_cases:
        distance = math.sqrt(dx * dx + dy * dy)
        print(f"\n📍 {description}")
        print(f"   目标距离: {distance:.1f}像素")
        
        # 计算移动步骤
        steps = smooth_mover.calculate_movement_steps(dx, dy)
        print(f"   移动步数: {len(steps)}步")
        
        # 显示每一步的移动
        total_actual_distance = 0
        for i, (step_x, step_y) in enumerate(steps):
            step_distance = math.sqrt(step_x * step_x + step_y * step_y)
            total_actual_distance += step_distance
            print(f"   步骤{i+1}: ({step_x:6.1f}, {step_y:6.1f}) 距离: {step_distance:6.1f}像素")
        
        print(f"   总实际距离: {total_actual_distance:.1f}像素")
        print(f"   精度误差: {abs(distance - total_actual_distance):.1f}像素")
        
        # 模拟实际移动
        print("   实际移动:")
        start_time = time.time()
        for step_x, step_y in steps:
            mock_move_function(step_x, step_y)
        end_time = time.time()
        
        move_time = (end_time - start_time) * 1000
        speed = distance / (move_time / 1000) if move_time > 0 else float('inf')
        print(f"   移动耗时: {move_time:.1f}ms")
        print(f"   移动速度: {speed:.0f}像素/秒")

def test_step_size_analysis():
    """分析步长分布"""
    print("\n\n📊 步长分布分析")
    print("=" * 50)
    
    smooth_mover = NonBlockingSmoothMovement(mock_move_function)
    
    distances = [50, 100, 127, 150, 200, 254, 300, 400, 500]
    
    for distance in distances:
        # 水平移动测试
        steps = smooth_mover.calculate_movement_steps(distance, 0)
        step_sizes = [abs(step_x) for step_x, step_y in steps]
        avg_step_size = sum(step_sizes) / len(step_sizes) if step_sizes else 0
        max_step_size = max(step_sizes) if step_sizes else 0
        
        print(f"距离{distance:3d}像素: {len(steps)}步, 平均步长{avg_step_size:5.1f}, 最大步长{max_step_size:5.1f}")

if __name__ == "__main__":
    test_movement_efficiency()
    test_step_size_analysis()
    
    print("\n✅ 测试完成")
    print("\n优化要点:")
    print("- 最小步长提升到120像素，接近硬件上限127")
    print("- 步数计算优化，减少总移动次数")
    print("- 每步移动尽可能接近硬件上限，提升移动速度")