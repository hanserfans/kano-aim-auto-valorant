#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
抛物线轨迹移动测试脚本

测试新的完全对称抛物线轨迹算法
"""

import sys
import time
import math
from non_blocking_smooth_movement import create_non_blocking_smooth_movement_system

def mock_move_function(x: float, y: float) -> bool:
    """模拟移动函数，打印移动信息"""
    distance = math.sqrt(x*x + y*y)
    print(f"   🎯 移动: ({x:+6.1f}, {y:+6.1f}) 距离: {distance:5.1f}px")
    time.sleep(0.01)  # 模拟移动延迟
    return True

def test_parabolic_trajectory():
    """测试抛物线轨迹"""
    print("🎯 完全对称抛物线轨迹测试")
    print("=" * 50)
    
    # 创建移动系统
    smooth_mover = create_non_blocking_smooth_movement_system(mock_move_function)
    
    # 测试用例
    test_cases = [
        (100, 0, "水平移动"),
        (0, 100, "垂直移动"),
        (100, 100, "对角移动"),
        (150, 50, "长距离水平偏移"),
        (50, 150, "长距离垂直偏移"),
        (-100, -100, "负方向对角移动")
    ]
    
    for i, (dx, dy, description) in enumerate(test_cases, 1):
        print(f"\n📋 测试 {i}: {description}")
        print(f"   目标: ({dx:+4.0f}, {dy:+4.0f}) 距离: {math.sqrt(dx*dx + dy*dy):.1f}px")
        print("   移动轨迹:")
        
        # 执行移动
        success = smooth_mover.move_to_target(dx, dy)
        
        # 等待移动完成
        time.sleep(1.0)
        
        print(f"   结果: {'✅ 成功' if success else '❌ 失败'}")
        print("-" * 40)
    
    # 获取统计信息
    status = smooth_mover.get_movement_status()
    print(f"\n📊 移动统计:")
    print(f"   总移动次数: {status['total_movements']}")
    print(f"   成功移动: {status['successful_movements']}")
    print(f"   中断移动: {status['interrupted_movements']}")
    print(f"   成功率: {status['success_rate']:.1f}%")
    
    # 获取衰减信息
    decay_info = smooth_mover.get_decay_info()
    print(f"\n⚙️ 衰减配置:")
    print(f"   当前策略: {decay_info['current_strategy']}")
    print(f"   衰减系数: {decay_info['decay_factor']}")
    print(f"   第一步占比: {decay_info['first_step_percentage']:.1f}%")
    
    # 停止系统
    smooth_mover.stop()
    print("\n🏁 测试完成")

def test_convergence():
    """测试收敛性"""
    print("\n🎯 收敛性测试")
    print("=" * 50)
    
    smooth_mover = create_non_blocking_smooth_movement_system(mock_move_function)
    
    # 测试小距离移动的收敛性
    small_moves = [
        (5, 0, "5px水平"),
        (0, 5, "5px垂直"),
        (3, 4, "5px对角"),
        (10, 2, "10px偏移"),
        (2, 10, "10px垂直偏移")
    ]
    
    for dx, dy, description in small_moves:
        print(f"\n📋 收敛测试: {description}")
        print(f"   目标: ({dx:+2.0f}, {dy:+2.0f})")
        
        success = smooth_mover.move_to_target(dx, dy)
        time.sleep(0.5)
        
        print(f"   结果: {'✅ 收敛' if success else '❌ 未收敛'}")
    
    smooth_mover.stop()
    print("\n🏁 收敛测试完成")

if __name__ == "__main__":
    try:
        test_parabolic_trajectory()
        test_convergence()
    except KeyboardInterrupt:
        print("\n\n⚠️ 用户中断测试")
    except Exception as e:
        print(f"\n❌ 测试出错: {e}")
        import traceback
        traceback.print_exc()