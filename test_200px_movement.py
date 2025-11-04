#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试200像素移动的处理能力
"""

import time
import math
from non_blocking_smooth_movement import NonBlockingSmoothMovement

def mock_move_function(dx: float, dy: float) -> bool:
    """模拟鼠标移动函数"""
    distance = math.sqrt(dx * dx + dy * dy)
    print(f"    移动步骤: ({dx:.1f}, {dy:.1f}) - 距离: {distance:.1f}px")
    return True

def test_200px_movement():
    """测试200像素移动"""
    print("=" * 60)
    print("测试200像素移动处理能力")
    print("=" * 60)
    
    # 创建移动系统
    movement_system = NonBlockingSmoothMovement(mock_move_function)
    
    # 显示当前参数
    print(f"\n当前移动参数:")
    print(f"  最大步数: {movement_system.max_steps}")
    print(f"  最小步长: {movement_system.min_step_size}px")
    print(f"  基础延迟: {movement_system.base_step_delay * 1000:.1f}ms")
    print(f"  延迟变化: ±{movement_system.step_delay_variance * 1000:.1f}ms")
    
    # 测试不同距离的移动
    test_cases = [
        (200, 0, "水平200px"),
        (0, 200, "垂直200px"),
        (141, 141, "对角200px (141,141)"),
        (160, 120, "斜向200px (160,120)"),
        (300, 0, "水平300px"),
        (212, 212, "对角300px (212,212)"),
        (100, 0, "水平100px"),
        (50, 50, "对角71px (50,50)")
    ]
    
    for i, (dx, dy, description) in enumerate(test_cases, 1):
        distance = math.sqrt(dx * dx + dy * dy)
        print(f"\n{i}. 测试 {description} (实际距离: {distance:.1f}px)")
        print("-" * 50)
        
        # 计算移动步骤
        steps = movement_system.calculate_movement_steps(dx, dy)
        
        print(f"  计算步数: {len(steps)}")
        print(f"  移动步骤:")
        
        total_distance = 0
        for j, (step_x, step_y) in enumerate(steps):
            step_distance = math.sqrt(step_x * step_x + step_y * step_y)
            total_distance += step_distance
            delay = movement_system.get_step_delay(j, len(steps), step_distance)
            print(f"    步骤{j+1}: ({step_x:.1f}, {step_y:.1f}) - {step_distance:.1f}px - 延迟{delay*1000:.1f}ms")
        
        print(f"  总移动距离: {total_distance:.1f}px (目标: {distance:.1f}px)")
        print(f"  距离误差: {abs(total_distance - distance):.1f}px")
        
        # 计算总时间
        total_time = sum(movement_system.get_step_delay(j, len(steps), 
                        math.sqrt(step[0]**2 + step[1]**2)) 
                        for j, step in enumerate(steps[:-1]))  # 最后一步没有延迟
        print(f"  预计总时间: {total_time*1000:.1f}ms")
        
        # 验证精度
        if abs(total_distance - distance) < 1.0:
            print(f"  ✅ 精度良好 (误差 < 1px)")
        else:
            print(f"  ⚠️  精度一般 (误差 {abs(total_distance - distance):.1f}px)")
        
        # 验证速度
        if total_time < 0.020:  # 20ms以内
            print(f"  ✅ 速度优秀 ({total_time*1000:.1f}ms)")
        elif total_time < 0.050:  # 50ms以内
            print(f"  ✅ 速度良好 ({total_time*1000:.1f}ms)")
        else:
            print(f"  ⚠️  速度较慢 ({total_time*1000:.1f}ms)")
    
    print(f"\n" + "=" * 60)
    print("测试结论:")
    print("=" * 60)
    
    # 分析200px移动能力
    steps_200 = movement_system.calculate_movement_steps(200, 0)
    time_200 = sum(movement_system.get_step_delay(j, len(steps_200), 
                   math.sqrt(step[0]**2 + step[1]**2)) 
                   for j, step in enumerate(steps_200[:-1]))
    
    print(f"200像素水平移动分析:")
    print(f"  步数: {len(steps_200)} 步")
    print(f"  时间: {time_200*1000:.1f}ms")
    print(f"  平均步长: {200/len(steps_200):.1f}px/步")
    print(f"  移动速度: {200/time_200:.0f}px/s")
    
    # 判断是否能够处理200px锁头
    if len(steps_200) <= movement_system.max_steps and time_200 < 0.030:
        print(f"\n✅ 当前参数可以很好地处理200像素锁头移动")
        print(f"   - 步数在限制内 ({len(steps_200)}/{movement_system.max_steps})")
        print(f"   - 响应时间快 ({time_200*1000:.1f}ms < 30ms)")
    elif len(steps_200) <= movement_system.max_steps:
        print(f"\n✅ 当前参数可以处理200像素锁头移动")
        print(f"   - 步数在限制内 ({len(steps_200)}/{movement_system.max_steps})")
        print(f"   - 响应时间可接受 ({time_200*1000:.1f}ms)")
    else:
        print(f"\n⚠️  当前参数处理200像素移动可能不够理想")
        print(f"   - 步数可能过多 ({len(steps_200)}/{movement_system.max_steps})")
        print(f"   - 建议调整参数")
    
    # 停止系统
    movement_system.stop()

if __name__ == "__main__":
    test_200px_movement()