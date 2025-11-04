#!/usr/bin/env python3
"""
增强目标选择系统测试脚本
"""

from enhanced_target_selection_system import create_enhanced_target_system
import pandas as pd
import time

def test_enhanced_target_system():
    """测试增强目标选择系统的功能"""
    
    # 创建系统
    system = create_enhanced_target_system()
    print('✅ 增强目标选择系统创建成功')
    print(f'距离权重因子: {system.distance_weight_factor}')
    print(f'移动锁定时长: {system.movement_lock_duration}s')
    print(f'移动完成阈值: {system.movement_completion_threshold}px')

    # 测试距离计算
    test_targets = pd.DataFrame([
        {'current_mid_x': 100, 'current_mid_y': 100, 'height': 40, 'confidence': 0.8},
        {'current_mid_x': 200, 'current_mid_y': 200, 'height': 35, 'confidence': 0.9},
        {'current_mid_x': 50, 'current_mid_y': 50, 'height': 30, 'confidence': 0.7}
    ])

    crosshair_x, crosshair_y = 160, 160
    current_time = time.time()

    print('\n🎯 测试距离权重计算:')
    for i, row in test_targets.iterrows():
        distance_score = system.calculate_weighted_distance_score(
            row['current_mid_x'], row['current_mid_y'], row['height'], 
            crosshair_x, crosshair_y, row['confidence']
        )
        x, y, conf = row['current_mid_x'], row['current_mid_y'], row['confidence']
        print(f'目标{i+1}: 位置({x}, {y}), 置信度{conf}, 加权距离评分: {distance_score:.2f}')

    # 测试目标选择
    print('\n🎯 测试最佳目标选择:')
    best_target = system.select_best_target(test_targets, crosshair_x, crosshair_y, current_time)
    if best_target:
        x, y = best_target['x'], best_target['y']
        score = best_target['weighted_score']
        print(f'最佳目标: 位置({x:.1f}, {y:.1f}), 评分: {score:.2f}')
    else:
        print('未找到最佳目标')

    # 测试移动锁定功能
    print('\n🎯 测试移动锁定功能:')
    print(f'当前是否允许切换目标: {system.should_allow_target_switch(current_time)}')
    
    # 模拟移动锁定状态（通过选择目标自动触发）
    if best_target:
        print(f'目标已选择，系统自动进入移动锁定状态')
        
        # 等待一段时间后测试
        time.sleep(0.1)
        new_time = time.time()
        print(f'0.1秒后是否允许切换目标: {system.should_allow_target_switch(new_time)}')
        
        # 再等待更长时间测试锁定过期
        time.sleep(0.6)  # 超过0.5秒锁定时间
        final_time = time.time()
        print(f'0.6秒后（锁定过期）是否允许切换目标: {system.should_allow_target_switch(final_time)}')

    # 测试目标优先级信息
    print('\n🎯 目标优先级信息:')
    priority_info = system.get_target_priority_info(test_targets, crosshair_x, crosshair_y)
    print(priority_info)

    # 测试系统状态
    print('\n🎯 系统状态信息:')
    status_info = system.get_status_info()
    print(status_info)

    print('\n✅ 增强目标选择系统功能测试完成')
    
    return True

if __name__ == "__main__":
    test_enhanced_target_system()