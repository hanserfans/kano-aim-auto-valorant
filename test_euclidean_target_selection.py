#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试基于欧几里得距离的目标选择算法
验证修复后的目标选择是否正确选择离准星最近的目标
"""

import pandas as pd
import numpy as np

def calculate_distance_to_crosshair_simple(target_x, target_y, box_height, crosshair_x, crosshair_y):
    """计算目标头部到准星的欧几里得距离"""
    # 计算头部位置（头部在目标中心上方）
    headshot_offset = box_height * 0.38
    head_x = target_x
    head_y = target_y - headshot_offset
    
    # 计算头部到准星的欧几里得距离
    distance = ((head_x - crosshair_x)**2 + (head_y - crosshair_y)**2)**0.5
    return float(distance)

def test_target_selection():
    """测试目标选择算法"""
    print("🎯 测试基于欧几里得距离的目标选择算法")
    print("=" * 60)
    
    # 准星位置（屏幕中心）
    crosshair_x, crosshair_y = 160, 160
    print(f"准星位置: ({crosshair_x}, {crosshair_y})")
    
    # 模拟多个目标
    targets_data = [
        {'current_mid_x': 150, 'current_mid_y': 120, 'height': 40, 'confidence': 0.85},  # 目标1：左上
        {'current_mid_x': 170, 'current_mid_y': 140, 'height': 35, 'confidence': 0.92},  # 目标2：右上
        {'current_mid_x': 160, 'current_mid_y': 180, 'height': 45, 'confidence': 0.78},  # 目标3：正下
        {'current_mid_x': 200, 'current_mid_y': 160, 'height': 38, 'confidence': 0.88},  # 目标4：右侧
        {'current_mid_x': 120, 'current_mid_y': 160, 'height': 42, 'confidence': 0.95},  # 目标5：左侧
    ]
    
    targets = pd.DataFrame(targets_data)
    
    # 计算每个目标到准星的距离
    targets['distance_to_crosshair'] = targets.apply(
        lambda row: calculate_distance_to_crosshair_simple(
            row['current_mid_x'], row['current_mid_y'], row['height'], crosshair_x, crosshair_y
        ), axis=1
    )
    
    # 计算头部位置用于显示
    targets['head_x'] = targets['current_mid_x']
    targets['head_y'] = targets['current_mid_y'] - targets['height'] * 0.38
    
    print("\n📊 目标信息:")
    print("-" * 80)
    for idx, row in targets.iterrows():
        print(f"目标{idx+1}: 中心({row['current_mid_x']:.0f}, {row['current_mid_y']:.0f}) "
              f"头部({row['head_x']:.1f}, {row['head_y']:.1f}) "
              f"置信度={row['confidence']:.2f} "
              f"到准星距离={row['distance_to_crosshair']:.1f}")
    
    # 测试1: 纯距离选择（选择最近的目标）
    print("\n🎯 测试1: 纯距离选择")
    print("-" * 40)
    targets_by_distance = targets.sort_values('distance_to_crosshair')
    closest_target = targets_by_distance.iloc[0]
    print(f"最近目标: 目标{targets_by_distance.index[0]+1}")
    print(f"距离: {closest_target['distance_to_crosshair']:.1f} 像素")
    print(f"置信度: {closest_target['confidence']:.2f}")
    
    # 测试2: 综合评分选择（置信度 + 距离）
    print("\n🎯 测试2: 综合评分选择")
    print("-" * 40)
    
    # 标准化置信度和距离
    max_confidence = targets['confidence'].max()
    min_confidence = targets['confidence'].min()
    if max_confidence > min_confidence:
        targets['normalized_confidence'] = (targets['confidence'] - min_confidence) / (max_confidence - min_confidence)
    else:
        targets['normalized_confidence'] = 1.0
    
    max_distance = targets['distance_to_crosshair'].max()
    min_distance = targets['distance_to_crosshair'].min()
    if max_distance > min_distance:
        targets['normalized_distance'] = 1.0 - (targets['distance_to_crosshair'] - min_distance) / (max_distance - min_distance)
    else:
        targets['normalized_distance'] = 1.0
    
    # 计算综合评分
    confidence_weight = 2.0
    distance_weight = 1.0
    targets['selection_score'] = (targets['normalized_confidence'] * confidence_weight + 
                                 targets['normalized_distance'] * distance_weight)
    
    targets_by_score = targets.sort_values('selection_score', ascending=False)
    best_target = targets_by_score.iloc[0]
    
    print(f"最佳目标: 目标{targets_by_score.index[0]+1}")
    print(f"综合评分: {best_target['selection_score']:.3f}")
    print(f"距离: {best_target['distance_to_crosshair']:.1f} 像素")
    print(f"置信度: {best_target['confidence']:.2f}")
    
    # 显示所有目标的评分
    print("\n📈 所有目标评分:")
    print("-" * 80)
    for idx, row in targets_by_score.iterrows():
        print(f"目标{idx+1}: 评分={row['selection_score']:.3f} "
              f"距离={row['distance_to_crosshair']:.1f} "
              f"置信度={row['confidence']:.2f}")
    
    # 测试3: 验证欧几里得距离计算
    print("\n🧮 测试3: 验证欧几里得距离计算")
    print("-" * 40)
    
    # 手动计算第一个目标的距离
    target1 = targets.iloc[0]
    head_x = target1['current_mid_x']
    head_y = target1['current_mid_y'] - target1['height'] * 0.38
    manual_distance = ((head_x - crosshair_x)**2 + (head_y - crosshair_y)**2)**0.5
    
    print(f"目标1手动计算:")
    print(f"  头部位置: ({head_x:.1f}, {head_y:.1f})")
    print(f"  准星位置: ({crosshair_x}, {crosshair_y})")
    print(f"  手动计算距离: {manual_distance:.1f}")
    print(f"  函数计算距离: {target1['distance_to_crosshair']:.1f}")
    print(f"  计算是否一致: {'✅' if abs(manual_distance - target1['distance_to_crosshair']) < 0.01 else '❌'}")

if __name__ == "__main__":
    test_target_selection()