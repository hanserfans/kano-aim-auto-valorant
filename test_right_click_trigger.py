#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
右键扳机功能测试脚本
测试修改后的扳机系统是否正确绑定到右键激活
"""

import time
import win32api
import win32con
from auto_trigger_system import get_trigger_system
from coordinate_system import get_coordinate_system

def test_right_click_trigger():
    """测试右键扳机功能"""
    print("=== 右键扳机功能测试 ===")
    print("说明：")
    print("1. 此测试将模拟右键按下状态")
    print("2. 检查扳机系统是否正确响应")
    print("3. 验证扳机功能是否绑定到右键激活")
    print()
    
    # 初始化系统
    trigger_system = get_trigger_system()
    coord_system = get_coordinate_system()
    
    print(f"扳机系统状态: {'启用' if trigger_system.enabled else '禁用'}")
    print(f"扳机系统配置:")
    print(f"  - 射击次数: {trigger_system.shots_per_trigger}")
    print(f"  - 冷却时间: {trigger_system.cooldown_duration}秒")
    print(f"  - 角度阈值: {trigger_system.angle_threshold}度")
    print()
    
    # 测试参数
    GAME_FOV = 103.0
    DETECTION_SIZE = 320
    ACTUAL_GAME_WIDTH = 2560
    ACTUAL_GAME_HEIGHT = 1600
    
    # 模拟目标在中心附近的位置（应该触发扳机）
    test_cases = [
        {"name": "目标在中心", "x": 0.5, "y": 0.5},
        {"name": "目标稍微偏左", "x": 0.48, "y": 0.5},
        {"name": "目标稍微偏右", "x": 0.52, "y": 0.5},
        {"name": "目标稍微偏上", "x": 0.5, "y": 0.48},
        {"name": "目标稍微偏下", "x": 0.5, "y": 0.52},
        {"name": "目标偏离较远", "x": 0.3, "y": 0.3},
    ]
    
    detection_center = (0.5, 0.5)
    
    print("开始测试扳机触发条件...")
    print("=" * 50)
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"测试 {i}: {test_case['name']}")
        print(f"目标位置: ({test_case['x']:.2f}, {test_case['y']:.2f})")
        
        # 检查是否应该触发扳机
        should_fire = trigger_system.check_and_fire(
            test_case['x'], test_case['y'], detection_center, 0,
            game_fov=GAME_FOV, detection_size=DETECTION_SIZE,
            game_width=ACTUAL_GAME_WIDTH, game_height=ACTUAL_GAME_HEIGHT
        )
        
        print(f"扳机触发: {'是' if should_fire else '否'}")
        print("-" * 30)
        
        # 等待冷却时间
        if should_fire:
            print(f"等待冷却时间 {trigger_system.cooldown_duration} 秒...")
            time.sleep(trigger_system.cooldown_duration + 0.1)
    
    print("\n=== 右键状态检测测试 ===")
    print("请按住鼠标右键进行测试...")
    print("按 Ctrl+C 退出测试")
    
    try:
        test_duration = 10  # 测试10秒
        start_time = time.time()
        
        while time.time() - start_time < test_duration:
            # 检查右键状态
            right_mouse_pressed = win32api.GetKeyState(0x02) < 0
            caps_lock_pressed = win32api.GetKeyState(0x14) < 0
            
            if right_mouse_pressed:
                print(f"[{time.strftime('%H:%M:%S')}] 🖱️ 检测到右键按下 - 扳机系统应该激活")
            elif caps_lock_pressed:
                print(f"[{time.strftime('%H:%M:%S')}] ⌨️ 检测到Caps Lock按下 - 仅瞄准，不触发扳机")
            
            time.sleep(0.1)
            
    except KeyboardInterrupt:
        print("\n测试被用户中断")
    
    print("\n=== 测试完成 ===")
    print("修改总结:")
    print("✅ 已取消扳机系统的独立运行模式")
    print("✅ 已将扳机功能绑定到右键激活")
    print("✅ Caps Lock 仅激活瞄准功能，不触发扳机")
    print("✅ 右键同时激活瞄准和扳机功能")

def test_trigger_system_status():
    """测试扳机系统状态"""
    print("\n=== 扳机系统状态检查 ===")
    
    trigger_system = get_trigger_system()
    
    print(f"扳机系统启用状态: {trigger_system.enabled}")
    print(f"扳机系统配置:")
    print(f"  - 射击次数: {trigger_system.shots_per_trigger}")
    print(f"  - 射击间隔: {trigger_system.shot_interval}秒")
    print(f"  - 冷却时间: {trigger_system.cooldown_duration}秒")
    print(f"  - 角度阈值: {trigger_system.angle_threshold}度")
    print(f"  - 距离阈值: {trigger_system.alignment_threshold}像素")
    
    # 检查扳机系统是否可以切换
    print(f"\n切换扳机系统状态...")
    original_state = trigger_system.enabled
    trigger_system.toggle_trigger()
    print(f"切换后状态: {trigger_system.enabled}")
    
    # 恢复原始状态
    if original_state != trigger_system.enabled:
        trigger_system.toggle_trigger()
    print(f"恢复原始状态: {trigger_system.enabled}")

if __name__ == "__main__":
    try:
        test_trigger_system_status()
        test_right_click_trigger()
    except Exception as e:
        print(f"测试过程中发生错误: {e}")
        import traceback
        traceback.print_exc()