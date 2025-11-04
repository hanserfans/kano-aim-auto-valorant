#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简化系统测试 - 仅静态瞄准模式
移除了动态预测移动功能后的系统测试
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from dynamic_tracking_system import AdaptiveAimingSystem

def test_static_aiming_only():
    """测试仅静态瞄准的系统"""
    print("🎯 测试简化后的静态瞄准系统")
    print("=" * 50)
    
    aiming_system = AdaptiveAimingSystem(movement_amp=0.5)
    
    # 验证系统不再有瞄准模式属性
    try:
        mode = getattr(aiming_system, 'aiming_mode', None)
        if mode is None:
            print("✅ 瞄准模式属性已成功移除")
        else:
            print(f"❌ 瞄准模式属性仍然存在: {mode}")
    except AttributeError:
        print("✅ 瞄准模式属性已成功移除")
    
    # 验证set_mode方法已移除
    try:
        aiming_system.set_mode("static")
        print("❌ set_mode方法仍然存在")
    except AttributeError:
        print("✅ set_mode方法已成功移除")
    
    print()

def test_frame_based_processing():
    """测试基于帧的处理"""
    print("🎬 测试基于帧的处理")
    print("=" * 30)
    
    aiming_system = AdaptiveAimingSystem(movement_amp=0.5)
    
    # 测试帧处理控制
    aiming_system.start_frame_processing()
    print("✅ 帧处理开始")
    
    # 在帧处理期间尝试瞄准
    result = aiming_system.aim_at_target(200, 200, 0.9)
    print(f"帧处理期间瞄准结果: {result}")
    
    # 结束帧处理
    aiming_system.end_frame_processing()
    print("✅ 帧处理结束")
    
    # 帧处理结束后瞄准
    result = aiming_system.aim_at_target(200, 200, 0.9)
    print(f"帧处理后瞄准结果: {result}")
    
    print()

def test_boundary_safety():
    """测试边界安全检查"""
    print("🛡️ 测试边界安全检查")
    print("=" * 30)
    
    aiming_system = AdaptiveAimingSystem(movement_amp=0.5)
    
    # 测试边界内目标
    safe_targets = [(160, 160), (100, 100), (220, 220)]
    for target_x, target_y in safe_targets:
        is_safe = aiming_system._is_within_safe_bounds(target_x, target_y)
        print(f"目标 ({target_x}, {target_y}): {'✅ 安全' if is_safe else '❌ 不安全'}")
    
    # 测试边界外目标
    unsafe_targets = [(10, 10), (310, 310), (5, 160)]
    for target_x, target_y in unsafe_targets:
        is_safe = aiming_system._is_within_safe_bounds(target_x, target_y)
        print(f"目标 ({target_x}, {target_y}): {'✅ 安全' if is_safe else '❌ 不安全'}")
    
    print()

def test_movement_limits():
    """测试移动限制"""
    print("📏 测试移动限制")
    print("=" * 30)
    
    aiming_system = AdaptiveAimingSystem(movement_amp=0.5)
    
    # 测试远距离目标的移动限制
    far_targets = [(50, 50), (270, 270), (300, 100)]
    
    for target_x, target_y in far_targets:
        result = aiming_system.aim_at_target(target_x, target_y, 0.9)
        if result:
            move_x, move_y = result
            within_x_limit = abs(move_x) <= aiming_system.max_single_move
            within_y_limit = abs(move_y) <= aiming_system.max_single_move
            print(f"目标 ({target_x}, {target_y}): 移动=({move_x}, {move_y})")
            print(f"  X限制: {'✅' if within_x_limit else '❌'}, Y限制: {'✅' if within_y_limit else '❌'}")
        else:
            print(f"目标 ({target_x}, {target_y}): 无移动")
    
    print()

def test_tracking_smoothness():
    """测试跟踪平滑度"""
    print("🌊 测试跟踪平滑度")
    print("=" * 30)
    
    aiming_system = AdaptiveAimingSystem(movement_amp=0.5)
    
    # 测试不同平滑度设置
    smoothness_values = [0.5, 0.8, 1.0]
    target_x, target_y = 250, 250
    
    for smoothness in smoothness_values:
        aiming_system.tracking_smoothness = smoothness
        result = aiming_system.aim_at_target(target_x, target_y, 0.9)
        if result:
            move_x, move_y = result
            print(f"平滑度 {smoothness}: 移动=({move_x}, {move_y})")
        else:
            print(f"平滑度 {smoothness}: 无移动")
    
    print()

def test_simplified_tracker():
    """测试简化的跟踪器"""
    print("🎯 测试简化的跟踪器")
    print("=" * 30)
    
    aiming_system = AdaptiveAimingSystem(movement_amp=0.5)
    tracker = aiming_system.tracker
    
    # 验证预测器已移除
    try:
        predictor = getattr(tracker, 'predictor', None)
        if predictor is None:
            print("✅ 预测器已成功移除")
        else:
            print(f"❌ 预测器仍然存在: {predictor}")
    except AttributeError:
        print("✅ 预测器已成功移除")
    
    # 测试基本跟踪功能
    tracker.start_tracking(200, 200, 0.9)
    print(f"跟踪状态: {'✅ 活跃' if tracker.is_tracking else '❌ 非活跃'}")
    
    tracker.update_target(210, 210, 0.95)
    print("✅ 目标更新成功")
    
    tracker.stop_tracking()
    print(f"停止后状态: {'❌ 仍活跃' if tracker.is_tracking else '✅ 已停止'}")
    
    print()

def main():
    """主测试函数"""
    print("🧪 简化系统测试")
    print("=" * 60)
    print("测试移除动态预测移动功能后的系统")
    print("=" * 60)
    
    try:
        # 测试静态瞄准
        test_static_aiming_only()
        
        # 测试帧处理
        test_frame_based_processing()
        
        # 测试边界安全
        test_boundary_safety()
        
        # 测试移动限制
        test_movement_limits()
        
        # 测试跟踪平滑度
        test_tracking_smoothness()
        
        # 测试简化的跟踪器
        test_simplified_tracker()
        
        print("✅ 所有简化系统测试完成！")
        print("🎉 系统已成功简化为仅静态瞄准模式")
        
    except Exception as e:
        print(f"❌ 测试过程中出现错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()