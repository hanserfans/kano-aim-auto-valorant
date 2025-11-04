#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试简化的目标选择逻辑
验证基于欧几里得距离的目标选择是否正确工作
"""

import numpy as np
import pandas as pd

def test_simplified_target_selection():
    """测试简化的目标选择逻辑"""
    print("=== 测试简化的目标选择逻辑 ===\n")
    
    # 模拟准星位置（屏幕中心）
    center_screen = [960, 540]  # 1920x1080屏幕的中心
    
    # 模拟多个目标
    targets_data = [
        {'current_mid_x': 900, 'current_mid_y': 500, 'height': 100, 'confidence': 0.8},  # 距离准星较近
        {'current_mid_x': 1000, 'current_mid_y': 600, 'height': 120, 'confidence': 0.9}, # 距离准星中等，置信度高
        {'current_mid_x': 800, 'current_mid_y': 400, 'height': 80, 'confidence': 0.7},   # 距离准星最近，置信度低
        {'current_mid_x': 1100, 'current_mid_y': 700, 'height': 150, 'confidence': 0.95} # 距离准星最远，置信度最高
    ]
    
    targets = pd.DataFrame(targets_data)
    
    print("原始目标数据:")
    for i, target in targets.iterrows():
        print(f"目标 {i+1}: 位置({target.current_mid_x}, {target.current_mid_y}), 置信度: {target.confidence}")
    print()
    
    # 测试 centerOfScreen = True 的情况
    print("=== 测试 centerOfScreen = True (选择距离最近的目标) ===")
    centerOfScreen = True
    
    if centerOfScreen:
        # 计算到准星的欧几里得距离
        targets["dist_from_center"] = np.sqrt(
            (targets.current_mid_x - center_screen[0])**2 + 
            (targets.current_mid_y - center_screen[1])**2
        )
        
        # 按距离排序
        targets_sorted = targets.sort_values("dist_from_center")
        
        print("距离计算结果:")
        for i, target in targets_sorted.iterrows():
            distance = target.dist_from_center
            print(f"目标 {i+1}: 距离准星 {distance:.2f} 像素, 置信度: {target.confidence}")
        
        # 选择最近的目标
        selected_target = targets_sorted.iloc[0]
        print(f"\n选中目标: 目标位置({selected_target.current_mid_x}, {selected_target.current_mid_y})")
        print(f"距离: {selected_target.dist_from_center:.2f} 像素")
        print(f"置信度: {selected_target.confidence}")
    
    print("\n" + "="*50 + "\n")
    
    # 测试 centerOfScreen = False 的情况
    print("=== 测试 centerOfScreen = False (选择置信度最高的目标) ===")
    centerOfScreen = False
    
    if not centerOfScreen:
        # 按置信度排序（降序）
        targets_sorted = targets.sort_values("confidence", ascending=False)
        
        print("置信度排序结果:")
        for i, target in targets_sorted.iterrows():
            print(f"目标 {i+1}: 置信度 {target.confidence}, 位置({target.current_mid_x}, {target.current_mid_y})")
        
        # 选择置信度最高的目标
        selected_target = targets_sorted.iloc[0]
        print(f"\n选中目标: 目标位置({selected_target.current_mid_x}, {selected_target.current_mid_y})")
        print(f"置信度: {selected_target.confidence}")
    
    print("\n" + "="*50 + "\n")
    
    # 测试头部偏移计算
    print("=== 测试头部偏移计算 ===")
    
    test_target = targets.iloc[0]
    xMid = test_target.current_mid_x
    yMid = test_target.current_mid_y
    box_height = test_target.height
    
    print(f"测试目标: 位置({xMid}, {yMid}), 高度: {box_height}")
    
    # 测试不同模式下的头部偏移
    for headshot_mode in [True, False]:
        if headshot_mode:
            headshot_offset = box_height * 0.38
            mode_name = "爆头模式"
        else:
            headshot_offset = box_height * 0.2
            mode_name = "普通模式"
        
        # 计算鼠标移动量（模拟屏幕宽度为1920）
        cWidth = 1920 // 2
        mouseMove = [xMid - cWidth, (yMid - headshot_offset) - 540]  # 540是屏幕高度的一半
        
        print(f"{mode_name}: 头部偏移 {headshot_offset:.1f}, 鼠标移动 ({mouseMove[0]}, {mouseMove[1]:.1f})")
    
    print("\n测试完成！")

def test_euclidean_distance_calculation():
    """测试欧几里得距离计算的准确性"""
    print("\n=== 测试欧几里得距离计算准确性 ===")
    
    center = [960, 540]
    test_points = [
        [960, 540],  # 同一点，距离应为0
        [970, 540],  # 水平距离10
        [960, 550],  # 垂直距离10
        [970, 550],  # 对角距离，应为sqrt(100+100)=14.14
        [800, 400],  # 较远距离
    ]
    
    for point in test_points:
        distance = np.sqrt((point[0] - center[0])**2 + (point[1] - center[1])**2)
        expected = ((point[0] - center[0])**2 + (point[1] - center[1])**2)**0.5
        print(f"点 {point} 到中心 {center} 的距离: {distance:.2f} (验证: {expected:.2f})")

if __name__ == "__main__":
    test_simplified_target_selection()
    test_euclidean_distance_calculation()