#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
头部跟踪测试脚本
测试基于头部位置的目标锁定机制
"""

import pandas as pd
import time
import math

# 模拟配置
headshot_mode = True
LOCK_DURATION = 1.5
LOCK_DISTANCE_THRESHOLD = 30

# 模拟全局变量
locked_target = None
lock_start_time = 0
target_lock_enabled = True

def calculate_head_position(target_row):
    """计算目标头部位置"""
    mid_x = target_row['current_mid_x']
    mid_y = target_row['current_mid_y']
    box_height = target_row['height']
    
    # 计算头部偏移（与瞄准逻辑保持一致）
    if headshot_mode:
        headshot_offset = box_height * 0.38
    else:
        headshot_offset = box_height * 0.2
    
    head_x = mid_x
    head_y = mid_y - headshot_offset  # 头部在中心点上方
    
    return head_x, head_y

def create_target_id(target_row):
    """创建基于头部位置的目标唯一标识"""
    head_x, head_y = calculate_head_position(target_row)
    confidence = target_row['confidence']
    return f"head_{int(head_x)}_{int(head_y)}_{int(confidence*100)}"

def find_best_target_with_lock(targets, current_time):
    """智能目标选择：优先考虑锁定目标（基于头部位置），然后选择最佳新目标"""
    global locked_target, lock_start_time
    
    if not target_lock_enabled or len(targets) == 0:
        return targets.iloc[0] if len(targets) > 0 else None
    
    # 检查当前锁定是否过期
    if locked_target and (current_time - lock_start_time) > LOCK_DURATION:
        print(f"[TARGET_LOCK] 🔓 目标锁定已过期 ({LOCK_DURATION}秒)")
        locked_target = None
        lock_start_time = 0
    
    # 如果有锁定目标，尝试在当前检测结果中找到它
    if locked_target:
        locked_head_x, locked_head_y = locked_target['head_x'], locked_target['head_y']
        
        # 计算当前所有目标的头部位置
        targets['head_x'] = targets.apply(lambda row: calculate_head_position(row)[0], axis=1)
        targets['head_y'] = targets.apply(lambda row: calculate_head_position(row)[1], axis=1)
        
        # 在当前目标中寻找与锁定目标头部最接近的目标
        targets['distance_to_locked_head'] = targets.apply(
            lambda row: ((row['head_x'] - locked_head_x)**2 + (row['head_y'] - locked_head_y)**2)**0.5,
            axis=1
        )
        
        # 找到距离锁定目标头部最近的目标
        closest_to_locked = targets.loc[targets['distance_to_locked_head'].idxmin()]
        
        # 如果距离在阈值内，继续锁定这个目标
        if closest_to_locked['distance_to_locked_head'] <= LOCK_DISTANCE_THRESHOLD:
            # 更新锁定目标的头部位置
            locked_target['head_x'] = closest_to_locked['head_x']
            locked_target['head_y'] = closest_to_locked['head_y']
            locked_target['x'] = closest_to_locked['current_mid_x']  # 保留中心点用于其他逻辑
            locked_target['y'] = closest_to_locked['current_mid_y']
            locked_target['confidence'] = closest_to_locked['confidence']
            
            print(f"[TARGET_LOCK] 🎯 继续锁定目标头部 - 距离: {closest_to_locked['distance_to_locked_head']:.1f}px")
            return closest_to_locked
        else:
            print(f"[TARGET_LOCK] 🔓 目标头部移动过远，解除锁定 - 距离: {closest_to_locked['distance_to_locked_head']:.1f}px")
            locked_target = None
            lock_start_time = 0
    
    # 没有锁定目标或锁定目标丢失，选择新目标
    best_target = targets.iloc[0]  # 已经按距离准星排序
    
    # 计算新目标的头部位置
    if 'head_x' not in targets.columns:
        targets['head_x'] = targets.apply(lambda row: calculate_head_position(row)[0], axis=1)
        targets['head_y'] = targets.apply(lambda row: calculate_head_position(row)[1], axis=1)
        # 重新获取best_target以包含head_x和head_y
        best_target = targets.iloc[0]
    
    # 锁定新目标（基于头部位置）
    locked_target = {
        'head_x': best_target['head_x'],
        'head_y': best_target['head_y'],
        'x': best_target['current_mid_x'],  # 保留中心点用于其他逻辑
        'y': best_target['current_mid_y'],
        'confidence': best_target['confidence']
    }
    lock_start_time = current_time
    
    print(f"[TARGET_LOCK] 🔒 锁定新目标头部 - 位置: ({best_target['head_x']:.1f}, {best_target['head_y']:.1f})")
    return best_target

def get_lock_status():
    """获取头部锁定状态信息"""
    if not locked_target:
        return "无头部锁定"
    
    remaining_time = LOCK_DURATION - (time.time() - lock_start_time)
    if remaining_time <= 0:
        return "头部锁定过期"
    
    head_pos = f"({locked_target.get('head_x', 0):.0f},{locked_target.get('head_y', 0):.0f})"
    return f"头部锁定中 {head_pos} ({remaining_time:.1f}s)"

def test_head_tracking_mechanism():
    """测试头部跟踪机制"""
    print("=" * 60)
    print("🎯 头部跟踪机制测试")
    print("=" * 60)
    
    # 测试场景1：单个目标头部跟踪
    print("\n📍 测试场景1：单个目标头部跟踪")
    targets1 = pd.DataFrame([
        {'current_mid_x': 960, 'current_mid_y': 540, 'height': 100, 'confidence': 0.85}
    ])
    
    current_time = time.time()
    selected = find_best_target_with_lock(targets1, current_time)
    head_x, head_y = calculate_head_position(selected)
    print(f"   选择目标: 中心({selected['current_mid_x']}, {selected['current_mid_y']}) -> 头部({head_x:.1f}, {head_y:.1f})")
    print(f"   锁定状态: {get_lock_status()}")
    
    # 测试场景2：目标头部轻微移动
    print("\n📍 测试场景2：目标头部轻微移动")
    targets2 = pd.DataFrame([
        {'current_mid_x': 965, 'current_mid_y': 545, 'height': 100, 'confidence': 0.83}  # 中心点移动5px
    ])
    
    time.sleep(0.1)
    current_time = time.time()
    selected = find_best_target_with_lock(targets2, current_time)
    head_x, head_y = calculate_head_position(selected)
    print(f"   选择目标: 中心({selected['current_mid_x']}, {selected['current_mid_y']}) -> 头部({head_x:.1f}, {head_y:.1f})")
    print(f"   锁定状态: {get_lock_status()}")
    
    # 测试场景3：多个目标，头部跟踪优先级
    print("\n📍 测试场景3：多个目标，头部跟踪优先级")
    targets3 = pd.DataFrame([
        {'current_mid_x': 970, 'current_mid_y': 550, 'height': 100, 'confidence': 0.80},  # 原目标继续移动
        {'current_mid_x': 800, 'current_mid_y': 400, 'height': 120, 'confidence': 0.90}   # 新目标（更高置信度）
    ])
    
    time.sleep(0.1)
    current_time = time.time()
    selected = find_best_target_with_lock(targets3, current_time)
    head_x, head_y = calculate_head_position(selected)
    print(f"   选择目标: 中心({selected['current_mid_x']}, {selected['current_mid_y']}) -> 头部({head_x:.1f}, {head_y:.1f})")
    print(f"   锁定状态: {get_lock_status()}")
    
    # 测试场景4：目标头部大幅移动（超出阈值）
    print("\n📍 测试场景4：目标头部大幅移动（超出阈值）")
    targets4 = pd.DataFrame([
        {'current_mid_x': 1100, 'current_mid_y': 700, 'height': 100, 'confidence': 0.75}  # 大幅移动
    ])
    
    time.sleep(0.1)
    current_time = time.time()
    selected = find_best_target_with_lock(targets4, current_time)
    head_x, head_y = calculate_head_position(selected)
    print(f"   选择目标: 中心({selected['current_mid_x']}, {selected['current_mid_y']}) -> 头部({head_x:.1f}, {head_y:.1f})")
    print(f"   锁定状态: {get_lock_status()}")
    
    # 测试场景5：头部位置计算对比
    print("\n📍 测试场景5：头部位置计算对比")
    test_target = pd.DataFrame([
        {'current_mid_x': 960, 'current_mid_y': 540, 'height': 100, 'confidence': 0.85}
    ]).iloc[0]
    
    head_x, head_y = calculate_head_position(test_target)
    center_x, center_y = test_target['current_mid_x'], test_target['current_mid_y']
    offset = center_y - head_y
    
    print(f"   目标中心: ({center_x}, {center_y})")
    print(f"   目标头部: ({head_x:.1f}, {head_y:.1f})")
    print(f"   头部偏移: {offset:.1f}px (向上)")
    print(f"   目标ID: {create_target_id(test_target)}")
    
    print("\n" + "=" * 60)
    print("✅ 头部跟踪机制测试完成")
    print("=" * 60)

if __name__ == "__main__":
    test_head_tracking_mechanism()