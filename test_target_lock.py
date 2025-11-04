#!/usr/bin/env python3
"""
目标锁定机制测试脚本
用于验证多目标场景下的目标选择和锁定功能
"""

import pandas as pd
import numpy as np
import time

# 模拟目标锁定机制的变量
locked_target = None
lock_start_time = None
LOCK_DURATION = 2.0  # 锁定持续时间（秒）
LOCK_DISTANCE_THRESHOLD = 50  # 锁定距离阈值（像素）
target_lock_enabled = True
last_mid_coord = None

def create_target_id(target_x, target_y, confidence):
    """
    创建目标的唯一标识符
    
    Args:
        target_x: 目标X坐标
        target_y: 目标Y坐标
        confidence: 置信度
        
    Returns:
        str: 目标唯一标识符
    """
    return f"{int(target_x)}_{int(target_y)}_{int(confidence*1000)}"

def find_best_target_with_lock(targets):
    """
    使用目标锁定机制进行智能目标选择
    
    Args:
        targets: DataFrame，包含检测到的所有目标
        
    Returns:
        dict: 选中的目标信息，如果没有合适目标则返回None
    """
    global locked_target, lock_start_time, target_lock_enabled
    
    if not target_lock_enabled or len(targets) == 0:
        return None
    
    current_time = time.time()
    
    # 检查当前锁定是否过期
    if locked_target is not None and lock_start_time is not None:
        if current_time - lock_start_time > LOCK_DURATION:
            print(f"[TARGET_LOCK] 锁定超时，释放目标锁定")
            locked_target = None
            lock_start_time = None
    
    # 如果有锁定目标，尝试在当前检测结果中找到它
    if locked_target is not None:
        locked_x = locked_target['current_mid_x']
        locked_y = locked_target['current_mid_y']
        
        # 计算所有目标与锁定目标的距离
        targets['distance_to_locked'] = np.sqrt(
            (targets['current_mid_x'] - locked_x)**2 + 
            (targets['current_mid_y'] - locked_y)**2
        )
        
        # 找到距离锁定目标最近的目标
        closest_to_locked = targets.loc[targets['distance_to_locked'].idxmin()]
        
        # 如果最近的目标在阈值范围内，继续锁定
        if closest_to_locked['distance_to_locked'] <= LOCK_DISTANCE_THRESHOLD:
            print(f"[TARGET_LOCK] 继续锁定目标，距离: {closest_to_locked['distance_to_locked']:.1f}px")
            return closest_to_locked.to_dict()
        else:
            print(f"[TARGET_LOCK] 锁定目标丢失，距离: {closest_to_locked['distance_to_locked']:.1f}px > {LOCK_DISTANCE_THRESHOLD}px")
            locked_target = None
            lock_start_time = None
    
    # 没有锁定目标或锁定目标丢失，选择新目标
    # 按距离准星的距离排序
    targets_sorted = targets.sort_values('distance_to_crosshair')
    best_target = targets_sorted.iloc[0]
    
    # 锁定新目标
    locked_target = best_target.to_dict()
    lock_start_time = current_time
    
    print(f"[TARGET_LOCK] 锁定新目标，距离准星: {best_target['distance_to_crosshair']:.1f}px")
    return locked_target

def get_lock_status():
    """
    获取当前锁定状态信息
    
    Returns:
        str: 锁定状态描述
    """
    global locked_target, lock_start_time
    
    if not target_lock_enabled:
        return "目标锁定已禁用"
    
    if locked_target is None:
        return "无锁定目标"
    
    if lock_start_time is None:
        return "锁定状态异常"
    
    current_time = time.time()
    remaining_time = LOCK_DURATION - (current_time - lock_start_time)
    
    if remaining_time <= 0:
        return "锁定已过期"
    
    return f"目标已锁定，剩余时间: {remaining_time:.1f}s"

def test_target_lock_mechanism():
    """测试目标锁定机制"""
    print("=" * 60)
    print("🎯 目标锁定机制测试")
    print("=" * 60)
    
    # 模拟多个目标的检测数据
    test_scenarios = [
        {
            "name": "场景1: 单个目标",
            "targets": pd.DataFrame([
                {"current_mid_x": 160, "current_mid_y": 160, "height": 50, "confidence": 0.9, "distance_to_crosshair": 20}
            ])
        },
        {
            "name": "场景2: 多个目标，选择最近的",
            "targets": pd.DataFrame([
                {"current_mid_x": 160, "current_mid_y": 160, "height": 50, "confidence": 0.9, "distance_to_crosshair": 20},
                {"current_mid_x": 200, "current_mid_y": 180, "height": 45, "confidence": 0.8, "distance_to_crosshair": 60},
                {"current_mid_x": 120, "current_mid_y": 140, "height": 55, "confidence": 0.85, "distance_to_crosshair": 45}
            ])
        },
        {
            "name": "场景3: 目标轻微移动（应该保持锁定）",
            "targets": pd.DataFrame([
                {"current_mid_x": 165, "current_mid_y": 165, "height": 50, "confidence": 0.9, "distance_to_crosshair": 25},
                {"current_mid_x": 200, "current_mid_y": 180, "height": 45, "confidence": 0.8, "distance_to_crosshair": 60}
            ])
        },
        {
            "name": "场景4: 目标大幅移动（应该切换目标）",
            "targets": pd.DataFrame([
                {"current_mid_x": 250, "current_mid_y": 250, "height": 50, "confidence": 0.9, "distance_to_crosshair": 120},
                {"current_mid_x": 170, "current_mid_y": 170, "height": 45, "confidence": 0.8, "distance_to_crosshair": 30}
            ])
        }
    ]
    
    for i, scenario in enumerate(test_scenarios):
        print(f"\n📋 {scenario['name']}")
        print("-" * 40)
        
        targets = scenario['targets']
        selected_target = find_best_target_with_lock(targets)
        
        if selected_target:
            print(f"✅ 选中目标: ({selected_target['current_mid_x']:.0f}, {selected_target['current_mid_y']:.0f})")
            print(f"📊 {get_lock_status()}")
        else:
            print("❌ 未选中任何目标")
        
        # 在场景2和3之间添加短暂延迟，模拟实际运行
        if i == 1:
            time.sleep(0.1)
    
    print("\n" + "=" * 60)
    print("✅ 测试完成")
    print("=" * 60)

if __name__ == "__main__":
    test_target_lock_mechanism()