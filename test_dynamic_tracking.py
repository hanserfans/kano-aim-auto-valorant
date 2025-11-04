#!/usr/bin/env python3
"""
动态跟踪系统测试脚本
用于验证动态跟踪系统的各项功能
"""

import time
import random
from dynamic_tracking_system import get_aiming_system

def test_static_mode():
    """测试静态模式"""
    print("=== 测试静态模式 ===")
    system = get_aiming_system()
    system.set_mode("static")
    
    # 模拟静止目标
    target_info = {
        'x': 160,
        'y': 150,
        'confidence': 0.8,
        'box_width': 50,
        'box_height': 80
    }
    
    mouse_x, mouse_y = 160, 160  # 鼠标位置
    
    movement = system.aim_at_target(target_info['x'], target_info['y'], target_info['confidence'], mouse_x, mouse_y)
    print(f"静态模式移动: {movement}")
    
    # 验证结果
    if movement is not None:
        print("✓ 静态模式正常工作")
    else:
        print("✗ 静态模式异常")

def test_predictive_mode():
    """测试预测模式"""
    print("\n=== 测试预测模式 ===")
    system = get_aiming_system()
    system.set_mode("predictive")
    
    # 模拟移动目标
    positions = [(150, 150), (152, 148), (154, 146), (156, 144)]
    mouse_x, mouse_y = 160, 160
    
    for i, (x, y) in enumerate(positions):
        target_info = {
            'x': x,
            'y': y,
            'confidence': 0.8,
            'box_width': 50,
            'box_height': 80
        }
        
        movement = system.aim_at_target(target_info['x'], target_info['y'], target_info['confidence'], mouse_x, mouse_y)
        print(f"帧 {i+1}: 目标位置({x}, {y}), 移动: {movement}")
        
        if i >= 2:  # 有足够历史数据后应该开始预测
            if movement is not None:
                print(f"✓ 预测模式在帧 {i+1} 正常工作")
            else:
                print(f"? 预测模式在帧 {i+1} 未产生移动")
        
        time.sleep(0.1)  # 模拟帧间隔

def test_adaptive_mode():
    """测试自适应模式"""
    print("\n=== 测试自适应模式 ===")
    system = get_aiming_system()
    system.set_mode("adaptive")
    
    # 模拟快速移动目标
    positions = [(150, 150), (158, 142), (166, 134), (174, 126)]  # 快速移动
    mouse_x, mouse_y = 160, 160
    
    for i, (x, y) in enumerate(positions):
        target_info = {
            'x': x,
            'y': y,
            'confidence': 0.8,
            'box_width': 50,
            'box_height': 80
        }
        
        movement = system.aim_at_target(target_info['x'], target_info['y'], target_info['confidence'], mouse_x, mouse_y)
        print(f"帧 {i+1}: 目标位置({x}, {y}), 移动: {movement}")
        
        if i >= 1:  # 有移动数据后应该开始自适应
            if movement is not None:
                print(f"✓ 自适应模式在帧 {i+1} 正常工作")
        
        time.sleep(0.1)

def test_mode_switching():
    """测试模式切换"""
    print("\n=== 测试模式切换 ===")
    system = get_aiming_system()
    
    modes = ["static", "predictive", "adaptive"]
    
    for mode in modes:
        system.set_mode(mode)
        current_mode = system.aiming_mode
        if current_mode == mode:
            print(f"✓ 成功切换到 {mode} 模式")
        else:
            print(f"✗ 切换到 {mode} 模式失败，当前模式: {current_mode}")

def test_timeout_mechanism():
    """测试超时机制"""
    print("\n=== 测试超时机制 ===")
    system = get_aiming_system()
    system.set_mode("predictive")
    
    # 开始跟踪
    target_info = {
        'x': 150,
        'y': 150,
        'confidence': 0.8,
        'box_width': 50,
        'box_height': 80
    }
    
    system.aim_at_target(target_info['x'], target_info['y'], target_info['confidence'], 160, 160)
    print("开始跟踪...")
    
    # 等待超时
    time.sleep(2.5)  # 超过2秒超时时间
    
    # 检查超时
    system.check_timeout()
    
    if not system.tracker.is_tracking:
        print("✓ 超时机制正常工作")
    else:
        print("✗ 超时机制异常")

def test_edge_cases():
    """测试边界情况"""
    print("\n=== 测试边界情况 ===")
    system = get_aiming_system()
    
    # 测试低置信度目标
    target_info = {
        'x': 150,
        'y': 150,
        'confidence': 0.3,  # 低置信度
        'box_width': 50,
        'box_height': 80
    }
    
    movement = system.aim_at_target(target_info['x'], target_info['y'], target_info['confidence'], 160, 160)
    print(f"低置信度目标移动: {movement}")
    
    # 测试极小移动
    target_info['x'] = 160.5  # 很小的偏移
    target_info['y'] = 160.5
    target_info['confidence'] = 0.8
    
    movement = system.aim_at_target(target_info['x'], target_info['y'], target_info['confidence'], 160, 160)
    print(f"极小偏移移动: {movement}")
    
    # 测试None输入
    try:
        movement = system.aim_at_target(None, None, 0.5, 160, 160)
        print(f"None输入处理: {movement}")
    except Exception as e:
        print(f"None输入异常: {e}")

def run_all_tests():
    """运行所有测试"""
    print("动态跟踪系统测试开始...\n")
    
    try:
        test_static_mode()
        test_predictive_mode()
        test_adaptive_mode()
        test_mode_switching()
        test_timeout_mechanism()
        test_edge_cases()
        
        print("\n=== 测试完成 ===")
        print("所有测试已执行完毕，请检查上述输出结果")
        
    except Exception as e:
        print(f"\n测试过程中发生错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    run_all_tests()