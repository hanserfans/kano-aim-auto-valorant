#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试非阻塞平滑移动系统的移动锁定机制
"""

import time
import threading
from non_blocking_smooth_movement import NonBlockingSmoothMovement

def mock_move_function(dx: float, dy: float) -> bool:
    """模拟鼠标移动函数"""
    print(f"    执行移动: ({dx:.1f}, {dy:.1f})")
    return True

def test_movement_lock():
    """测试移动锁定机制"""
    print("=" * 60)
    print("测试非阻塞平滑移动系统的移动锁定机制")
    print("=" * 60)
    
    # 创建移动系统
    movement_system = NonBlockingSmoothMovement(mock_move_function)
    
    print("\n1. 测试普通移动（可中断）")
    print("-" * 40)
    
    # 启动普通移动
    result1 = movement_system.move_to_target_normal(100, 50)
    print(f"启动普通移动结果: {result1}")
    
    # 等待一小段时间
    time.sleep(0.1)
    
    # 尝试切换到新目标（应该成功中断）
    result2 = movement_system.move_to_target_normal(200, 100)
    print(f"切换到新目标结果: {result2}")
    
    # 等待移动完成
    time.sleep(1.0)
    
    print("\n2. 测试锁定移动（不可中断）")
    print("-" * 40)
    
    # 启动锁定移动（头部瞄准）
    result3 = movement_system.move_to_head_position(150, 75)
    print(f"启动头部瞄准移动结果: {result3}")
    
    # 等待一小段时间
    time.sleep(0.1)
    
    # 尝试切换到新目标（应该被暂存）
    result4 = movement_system.move_to_target_normal(300, 150)
    print(f"尝试切换目标结果: {result4}")
    
    # 检查锁定状态
    lock_info = movement_system.get_lock_info()
    print(f"锁定状态: {lock_info}")
    
    # 等待锁定移动完成
    time.sleep(2.0)
    
    # 检查缓存目标是否被处理
    status = movement_system.get_movement_status()
    print(f"移动完成后状态: {status}")
    
    print("\n3. 测试连续锁定移动")
    print("-" * 40)
    
    # 启动第一个锁定移动
    result5 = movement_system.move_to_head_position(50, 25)
    print(f"第一个锁定移动结果: {result5}")
    
    # 立即尝试启动第二个锁定移动（应该被暂存）
    result6 = movement_system.move_to_head_position(75, 35)
    print(f"第二个锁定移动结果: {result6}")
    
    # 检查状态
    lock_info = movement_system.get_lock_info()
    print(f"连续锁定状态: {lock_info}")
    
    # 等待所有移动完成
    time.sleep(3.0)
    
    print("\n4. 测试强制解锁")
    print("-" * 40)
    
    # 启动锁定移动
    result7 = movement_system.move_to_head_position(200, 100)
    print(f"启动锁定移动结果: {result7}")
    
    # 等待一小段时间
    time.sleep(0.1)
    
    # 添加缓存目标
    result8 = movement_system.move_to_target_normal(250, 125)
    print(f"添加缓存目标结果: {result8}")
    
    # 强制解锁
    movement_system.force_unlock_movement()
    
    # 等待处理完成
    time.sleep(1.5)
    
    print("\n5. 最终状态统计")
    print("-" * 40)
    
    final_status = movement_system.get_movement_status()
    print(f"总移动次数: {final_status['total_movements']}")
    print(f"成功移动次数: {final_status['successful_movements']}")
    print(f"中断移动次数: {final_status['interrupted_movements']}")
    print(f"成功率: {final_status['success_rate']:.1f}%")
    print(f"当前锁定状态: {final_status['movement_locked']}")
    print(f"是否有缓存目标: {final_status['has_pending_target']}")
    
    # 停止系统
    movement_system.stop()
    
    print("\n测试完成！")
    print("=" * 60)

if __name__ == "__main__":
    test_movement_lock()