#!/usr/bin/env python3
"""
连续跟踪系统测试脚本
测试目标位置预测和惯性跟踪功能
"""

import time
import numpy as np
from target_prediction_system import ContinuousTrackingSystem

def test_continuous_tracking():
    """测试连续跟踪系统的功能"""
    print("=== 连续跟踪系统测试 ===")
    
    # 创建连续跟踪系统
    tracker = ContinuousTrackingSystem(
        max_prediction_time=1.0,
        inertial_decay_rate=0.9,
        confidence_threshold=0.3
    )
    
    print("1. 测试目标位置预测...")
    
    # 模拟目标移动轨迹（从左到右移动）
    base_time = time.time()
    target_positions = [
        (100, 160, base_time),
        (110, 160, base_time + 0.1),
        (120, 160, base_time + 0.2),
        (130, 160, base_time + 0.3),
        (140, 160, base_time + 0.4),
    ]
    
    # 添加目标位置历史
    for x, y, t in target_positions:
        tracker.predictor.add_position(x, y, t)
        tracker.last_target_time = t
        print(f"   添加目标位置: ({x}, {y}) at {t:.3f}")
    
    # 测试位置预测
    print("\n2. 测试位置预测...")
    crosshair_x, crosshair_y = 160, 160
    
    # 模拟目标丢失后的预测
    time.sleep(0.1)  # 等待一段时间
    tracking_result = tracker.get_tracking_position(crosshair_x, crosshair_y)
    
    if tracking_result:
        pred_x, pred_y, mode = tracking_result
        print(f"   预测结果: ({pred_x:.1f}, {pred_y:.1f}), 模式: {mode}")
        
        # 计算预期位置（基于线性移动）
        expected_x = 140 + 10 * 0.1  # 每0.1秒移动10像素
        print(f"   预期位置: ({expected_x:.1f}, 160)")
        
        # 检查预测精度
        error = abs(pred_x - expected_x)
        print(f"   预测误差: {error:.1f} 像素")
        
        if error < 5:
            print("   ✅ 位置预测测试通过")
        else:
            print("   ❌ 位置预测测试失败")
    else:
        print("   ❌ 无法获取预测位置")
    
    print("\n3. 测试惯性跟踪...")
    
    # 模拟鼠标移动
    movements = [
        (5, 0),   # 向右移动
        (5, 0),   # 继续向右
        (4, 1),   # 向右上移动
        (3, 2),   # 继续向右上
    ]
    
    for move_x, move_y in movements:
        tracker.update_movement(move_x, move_y)
        print(f"   更新移动向量: ({move_x}, {move_y})")
        time.sleep(0.05)
    
    # 测试惯性移动
    print("\n   测试惯性移动衰减:")
    for i in range(5):
        inertial_x, inertial_y = tracker.get_inertial_movement()
        print(f"   第{i+1}次: 惯性移动 ({inertial_x:.2f}, {inertial_y:.2f})")
        time.sleep(0.1)
        
        if abs(inertial_x) < 0.1 and abs(inertial_y) < 0.1:
            print("   ✅ 惯性移动正确衰减到停止")
            break
    else:
        print("   ❌ 惯性移动未正确衰减")
    
    print("\n4. 测试系统状态...")
    status = tracker.get_status()
    print(f"   跟踪模式: {status['mode']}")
    print(f"   历史记录数量: {status['history_count']}")
    print(f"   距离上次目标时间: {status['time_since_last_target']:.3f}s")
    print(f"   惯性跟踪状态: {status['is_inertial_tracking']}")
    print(f"   目标速度: ({status['velocity'][0]:.1f}, {status['velocity'][1]:.1f})")
    
    print("\n5. 测试完整跟踪流程...")
    
    # 清除之前的数据
    tracker.clear_tracking()
    
    # 模拟完整的跟踪场景
    print("   模拟目标出现...")
    current_time = time.time()
    
    # 目标出现并移动
    for i in range(3):
        x = 150 + i * 10
        y = 160
        tracker.update_target(x, y, 0.8)
        time.sleep(0.1)
    
    # 目标消失，测试预测
    print("   目标消失，测试预测...")
    time.sleep(0.1)
    
    result = tracker.get_tracking_position(160, 160)
    if result:
        pred_x, pred_y, mode = result
        print(f"   预测位置: ({pred_x:.1f}, {pred_y:.1f}), 模式: {mode}")
        print("   ✅ 完整跟踪流程测试通过")
    else:
        print("   ❌ 完整跟踪流程测试失败")
    
    print("\n=== 测试完成 ===")

if __name__ == "__main__":
    test_continuous_tracking()