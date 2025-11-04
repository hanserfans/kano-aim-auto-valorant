#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试150像素内移动步数优化
验证150像素内的移动是否最多分为2步
"""

import math
from non_blocking_smooth_movement import NonBlockingSmoothMovement


def mock_move_function(x: float, y: float) -> bool:
    """模拟移动函数"""
    print(f"  -> 执行移动: ({x:.1f}, {y:.1f})")
    return True


def test_movement_steps():
    """测试不同距离的移动步数"""
    
    # 创建移动系统
    movement_system = NonBlockingSmoothMovement(mock_move_function)
    
    # 测试用例：不同距离的移动
    test_cases = [
        # (dx, dy, 描述, 期望最大步数)
        (50, 0, "50像素水平移动", 2),
        (100, 0, "100像素水平移动", 2),
        (150, 0, "150像素水平移动（边界）", 2),
        (106, 106, "150像素对角移动（√(106²+106²)≈150）", 2),
        (160, 0, "160像素水平移动", 3),
        (200, 0, "200像素水平移动", 3),
        (240, 0, "240像素水平移动", 3),
        (250, 0, "250像素水平移动", 4),
        (320, 0, "320像素水平移动", 4),
        (350, 0, "350像素水平移动", 5),
    ]
    
    print("🎯 测试150像素内移动步数优化")
    print("=" * 60)
    
    all_passed = True
    
    for dx, dy, description, expected_max_steps in test_cases:
        distance = math.sqrt(dx * dx + dy * dy)
        steps = movement_system.calculate_movement_steps(dx, dy)
        actual_steps = len(steps)
        
        # 检查是否符合期望
        passed = actual_steps <= expected_max_steps
        if not passed:
            all_passed = False
        
        status = "✅ 通过" if passed else "❌ 失败"
        
        print(f"\n{description}")
        print(f"  距离: {distance:.1f}px")
        print(f"  期望最大步数: {expected_max_steps}")
        print(f"  实际步数: {actual_steps}")
        print(f"  结果: {status}")
        
        # 显示步骤详情
        if len(steps) <= 5:  # 只显示较少步数的详情
            print(f"  步骤详情:")
            for i, (step_x, step_y) in enumerate(steps):
                step_distance = math.sqrt(step_x * step_x + step_y * step_y)
                print(f"    步骤{i+1}: ({step_x:.1f}, {step_y:.1f}), 距离: {step_distance:.1f}px")
    
    print("\n" + "=" * 60)
    
    # 重点测试150像素内的移动
    print("\n🔍 重点验证：150像素内移动步数")
    print("-" * 40)
    
    critical_cases = [
        (149, 0),    # 149像素，应该是2步
        (150, 0),    # 150像素边界，应该是2步
        (105, 105),  # 对角线约148.5像素，应该是2步
        (106, 106),  # 对角线约150像素，应该是2步
    ]
    
    critical_passed = True
    
    for dx, dy in critical_cases:
        distance = math.sqrt(dx * dx + dy * dy)
        steps = movement_system.calculate_movement_steps(dx, dy)
        actual_steps = len(steps)
        
        passed = actual_steps <= 2
        if not passed:
            critical_passed = False
        
        status = "✅ 通过" if passed else "❌ 失败"
        
        print(f"移动({dx}, {dy}): 距离{distance:.1f}px, {actual_steps}步 {status}")
    
    print("\n" + "=" * 60)
    print(f"📊 测试结果总结:")
    print(f"  全部测试: {'✅ 通过' if all_passed else '❌ 失败'}")
    print(f"  150像素内测试: {'✅ 通过' if critical_passed else '❌ 失败'}")
    
    if all_passed and critical_passed:
        print(f"\n🎉 优化成功！150像素内的移动已限制为最多2步")
    else:
        print(f"\n⚠️  优化需要进一步调整")
    
    return all_passed and critical_passed


if __name__ == "__main__":
    test_movement_steps()