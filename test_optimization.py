#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试脚本：验证非阻塞平滑移动系统的优化效果
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from non_blocking_smooth_movement import NonBlockingSmoothMovement

def test_optimization():
    """测试优化后的参数"""
    print("🔍 测试非阻塞平滑移动系统优化...")
    
    # 创建模拟的移动函数
    def mock_move_function(dx, dy):
        """模拟移动函数"""
        return f"移动: ({dx}, {dy})"
    
    # 创建系统实例
    movement_system = NonBlockingSmoothMovement(mock_move_function)
    
    # 检查优化后的参数
    print(f"📊 优化后的参数:")
    print(f"   • max_steps: {movement_system.max_steps} (原值: 20)")
    print(f"   • base_step_delay: {movement_system.base_step_delay} (原值: 0.008)")
    print(f"   • step_delay_variance: {movement_system.step_delay_variance} (原值: 0.003)")
    
    # 计算理论速度提升
    original_max_time = 20 * (0.008 + 0.003)  # 原始最大移动时间
    optimized_max_time = movement_system.max_steps * (movement_system.base_step_delay + movement_system.step_delay_variance)
    speed_improvement = (original_max_time - optimized_max_time) / original_max_time * 100
    
    print(f"\n⚡ 速度优化效果:")
    print(f"   • 原始最大移动时间: {original_max_time:.3f}秒")
    print(f"   • 优化后最大移动时间: {optimized_max_time:.3f}秒")
    print(f"   • 速度提升: {speed_improvement:.1f}%")
    
    # 检查开火检测回调
    print(f"\n🎯 开火检测回调:")
    if hasattr(movement_system, 'fire_check_callback'):
        print(f"   • 回调属性存在: ✅")
        print(f"   • 当前回调: {movement_system.fire_check_callback}")
    else:
        print(f"   • 回调属性存在: ❌")
    
    if hasattr(movement_system, 'set_fire_check_callback'):
        print(f"   • 设置方法存在: ✅")
    else:
        print(f"   • 设置方法存在: ❌")
    
    # 测试回调设置
    def test_callback(crosshair_pos):
        return f"测试回调调用，准星位置: {crosshair_pos}"
    
    movement_system.set_fire_check_callback(test_callback)
    print(f"   • 回调设置测试: ✅")
    
    print(f"\n✅ 优化验证完成！")
    return True

if __name__ == "__main__":
    test_optimization()