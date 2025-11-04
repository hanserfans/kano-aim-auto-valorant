#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试320像素坐标系内的移动处理能力
"""

import time
import math
from non_blocking_smooth_movement import NonBlockingSmoothMovement

def mock_move_function(dx: float, dy: float) -> bool:
    """模拟鼠标移动函数"""
    distance = math.sqrt(dx * dx + dy * dy)
    print(f"    移动步骤: ({dx:.1f}, {dy:.1f}) - 距离: {distance:.1f}px")
    return True

def test_320px_coordinate_system():
    """测试320像素坐标系内的移动"""
    print("=" * 70)
    print("测试320像素坐标系内的移动处理能力")
    print("=" * 70)
    
    # 创建移动系统
    movement_system = NonBlockingSmoothMovement(mock_move_function)
    
    # 显示当前参数
    print(f"\n当前移动参数:")
    print(f"  最大步数: {movement_system.max_steps}")
    print(f"  最小步长: {movement_system.min_step_size}px")
    print(f"  基础延迟: {movement_system.base_step_delay * 1000:.1f}ms")
    print(f"  延迟变化: ±{movement_system.step_delay_variance * 1000:.1f}ms")
    
    # 320坐标系内的典型移动场景
    test_cases = [
        # 短距离移动
        (50, 30, "短距离移动 (50,30)"),
        (80, 60, "中短距离移动 (80,60)"),
        
        # 中等距离移动
        (120, 90, "中等距离移动 (120,90)"),
        (160, 120, "中长距离移动 (160,120)"),
        
        # 长距离移动（320坐标系内的最大可能移动）
        (200, 150, "长距离移动 (200,150)"),
        (250, 180, "超长距离移动 (250,180)"),
        (300, 200, "极长距离移动 (300,200)"),
        
        # 对角线移动（320坐标系的边界情况）
        (226, 226, "对角320px移动 (226,226)"),  # sqrt(226²+226²) ≈ 320
        (320, 0, "水平320px移动"),
        (0, 320, "垂直320px移动"),
        
        # 跨屏幕移动（从一角到另一角）
        (160, 160, "中心对角移动 (160,160)"),  # 约226px
        (240, 180, "3/4屏幕移动 (240,180)"),   # 约300px
    ]
    
    print(f"\n320坐标系移动测试结果:")
    print("=" * 70)
    
    performance_stats = []
    
    for i, (dx, dy, description) in enumerate(test_cases, 1):
        distance = math.sqrt(dx * dx + dy * dy)
        print(f"\n{i}. {description}")
        print(f"   目标距离: {distance:.1f}px")
        print("-" * 50)
        
        # 计算移动步骤
        steps = movement_system.calculate_movement_steps(dx, dy)
        
        print(f"  计算步数: {len(steps)}")
        
        # 验证总距离精度
        total_x = sum(step[0] for step in steps)
        total_y = sum(step[1] for step in steps)
        actual_distance = math.sqrt(total_x * total_x + total_y * total_y)
        distance_error = abs(actual_distance - distance)
        
        # 计算总时间
        total_time = sum(movement_system.get_step_delay(j, len(steps), 
                        math.sqrt(step[0]**2 + step[1]**2)) 
                        for j, step in enumerate(steps[:-1]))  # 最后一步没有延迟
        
        # 计算平均步长
        avg_step_size = distance / len(steps) if len(steps) > 0 else 0
        
        print(f"  总移动距离: {actual_distance:.1f}px (目标: {distance:.1f}px)")
        print(f"  距离误差: {distance_error:.2f}px")
        print(f"  预计总时间: {total_time*1000:.1f}ms")
        print(f"  平均步长: {avg_step_size:.1f}px/步")
        print(f"  移动速度: {distance/total_time:.0f}px/s")
        
        # 性能评估
        precision_ok = distance_error < 1.0
        speed_excellent = total_time < 0.015  # 15ms
        speed_good = total_time < 0.025       # 25ms
        steps_ok = len(steps) <= movement_system.max_steps
        
        status = []
        if precision_ok:
            status.append("✅ 精度优秀")
        else:
            status.append("⚠️ 精度一般")
            
        if speed_excellent:
            status.append("✅ 速度优秀")
        elif speed_good:
            status.append("✅ 速度良好")
        else:
            status.append("⚠️ 速度较慢")
            
        if steps_ok:
            status.append("✅ 步数合理")
        else:
            status.append("❌ 步数过多")
        
        print(f"  评估: {' | '.join(status)}")
        
        # 收集性能统计
        performance_stats.append({
            'distance': distance,
            'steps': len(steps),
            'time': total_time,
            'precision_ok': precision_ok,
            'speed_ok': speed_good,
            'steps_ok': steps_ok
        })
    
    # 性能统计分析
    print(f"\n" + "=" * 70)
    print("320坐标系移动能力分析")
    print("=" * 70)
    
    # 按距离分类统计
    short_moves = [s for s in performance_stats if s['distance'] <= 100]
    medium_moves = [s for s in performance_stats if 100 < s['distance'] <= 200]
    long_moves = [s for s in performance_stats if s['distance'] > 200]
    
    def analyze_category(moves, category_name):
        if not moves:
            return
        
        avg_time = sum(m['time'] for m in moves) / len(moves)
        avg_steps = sum(m['steps'] for m in moves) / len(moves)
        precision_rate = sum(m['precision_ok'] for m in moves) / len(moves) * 100
        speed_rate = sum(m['speed_ok'] for m in moves) / len(moves) * 100
        steps_rate = sum(m['steps_ok'] for m in moves) / len(moves) * 100
        
        print(f"\n{category_name} ({len(moves)}个测试):")
        print(f"  平均时间: {avg_time*1000:.1f}ms")
        print(f"  平均步数: {avg_steps:.1f}步")
        print(f"  精度达标率: {precision_rate:.0f}%")
        print(f"  速度达标率: {speed_rate:.0f}%")
        print(f"  步数达标率: {steps_rate:.0f}%")
    
    analyze_category(short_moves, "短距离移动 (≤100px)")
    analyze_category(medium_moves, "中距离移动 (100-200px)")
    analyze_category(long_moves, "长距离移动 (>200px)")
    
    # 整体评估
    total_precision_rate = sum(s['precision_ok'] for s in performance_stats) / len(performance_stats) * 100
    total_speed_rate = sum(s['speed_ok'] for s in performance_stats) / len(performance_stats) * 100
    total_steps_rate = sum(s['steps_ok'] for s in performance_stats) / len(performance_stats) * 100
    
    print(f"\n整体性能评估:")
    print(f"  精度达标率: {total_precision_rate:.0f}%")
    print(f"  速度达标率: {total_speed_rate:.0f}%")
    print(f"  步数达标率: {total_steps_rate:.0f}%")
    
    # 最关键的320px移动测试
    max_320_cases = [(226, 226), (320, 0), (0, 320)]
    print(f"\n320px边界移动测试:")
    for dx, dy in max_320_cases:
        distance = math.sqrt(dx * dx + dy * dy)
        steps = movement_system.calculate_movement_steps(dx, dy)
        time_cost = sum(movement_system.get_step_delay(j, len(steps), 
                       math.sqrt(step[0]**2 + step[1]**2)) 
                       for j, step in enumerate(steps[:-1]))
        
        print(f"  ({dx}, {dy}) - {distance:.0f}px: {len(steps)}步, {time_cost*1000:.1f}ms")
    
    # 参数建议
    print(f"\n参数优化建议:")
    if total_steps_rate < 100:
        print(f"  ❌ 当前最大步数({movement_system.max_steps})不足以处理320px移动")
        recommended_steps = max(4, max(len(movement_system.calculate_movement_steps(320, 0)), 
                                     len(movement_system.calculate_movement_steps(226, 226))))
        print(f"  建议最大步数: {recommended_steps}")
    else:
        print(f"  ✅ 当前最大步数({movement_system.max_steps})可以处理320px移动")
    
    if total_speed_rate < 80:
        print(f"  ⚠️  移动速度可能需要优化")
        print(f"  建议减少基础延迟或步数")
    else:
        print(f"  ✅ 移动速度表现良好")
    
    # 停止系统
    movement_system.stop()
    
    print(f"\n测试完成！")
    print("=" * 70)

if __name__ == "__main__":
    test_320px_coordinate_system()