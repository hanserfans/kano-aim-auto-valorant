#!/usr/bin/env python3
"""
角度阈值系统与动态跟踪系统集成测试
测试角度阈值对齐检查是否正常工作
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from dynamic_tracking_system import AdaptiveAimingSystem
from threshold_config import ThresholdConfig

def test_angle_threshold_integration():
    """测试角度阈值系统与动态跟踪系统的集成"""
    
    print("🧪 开始测试角度阈值系统与动态跟踪系统的集成...")
    
    # 1. 初始化动态跟踪系统
    print("\n1. 初始化动态跟踪系统...")
    aiming_system = AdaptiveAimingSystem()
    print(f"   ✅ 动态跟踪系统初始化完成")
    print(f"   - 初始角度阈值: {aiming_system.angle_threshold}°")
    print(f"   - 初始精确角度阈值: {aiming_system.precise_angle_threshold}°")
    print(f"   - 使用角度阈值: {aiming_system.use_angle_threshold}")
    
    # 2. 加载配置并更新角度阈值
    print("\n2. 加载配置并更新角度阈值...")
    threshold_config = ThresholdConfig()
    config = threshold_config.load_config()
    
    if config is not None:
        aiming_system.update_threshold_config(
            config.get('angle_threshold', 0.8),
            config.get('precise_angle_threshold', 0.5),
            config.get('use_angle_threshold', True)
        )
    else:
        # 使用默认值
        aiming_system.update_threshold_config(0.8, 0.5, True)
    
    print(f"   ✅ 配置更新完成")
    print(f"   - 更新后角度阈值: {aiming_system.angle_threshold}°")
    print(f"   - 更新后精确角度阈值: {aiming_system.precise_angle_threshold}°")
    print(f"   - 使用角度阈值: {aiming_system.use_angle_threshold}")
    
    # 3. 测试角度计算功能
    print("\n3. 测试角度计算功能...")
    
    # 测试用例：目标在不同位置的角度计算
    test_cases = [
        {
            "name": "目标在中心",
            "target_x": 160, "target_y": 160,
            "crosshair_x": 160, "crosshair_y": 160,
            "expected_aligned": True
        },
        {
            "name": "目标稍微偏离中心（应该对齐）",
            "target_x": 162, "target_y": 158,
            "crosshair_x": 160, "crosshair_y": 160,
            "expected_aligned": True
        },
        {
            "name": "目标明显偏离中心（不应该对齐）",
            "target_x": 180, "target_y": 140,
            "crosshair_x": 160, "crosshair_y": 160,
            "expected_aligned": False
        },
        {
            "name": "目标远离中心（不应该对齐）",
            "target_x": 200, "target_y": 120,
            "crosshair_x": 160, "crosshair_y": 160,
            "expected_aligned": False
        }
    ]
    
    # 游戏参数
    game_fov = 103.0
    detection_size = 320
    game_width = 2560
    game_height = 1600
    
    for i, case in enumerate(test_cases, 1):
        print(f"\n   测试用例 {i}: {case['name']}")
        
        # 计算角度偏移
        angle_offset = aiming_system.calculate_angle_offset(
            case['target_x'], case['target_y'],
            case['crosshair_x'], case['crosshair_y'],
            game_fov, detection_size, game_width, game_height
        )
        
        # 检查对齐状态
        is_aligned = aiming_system.is_target_aligned(
            case['target_x'], case['target_y'],
            case['crosshair_x'], case['crosshair_y'],
            game_fov, detection_size, game_width, game_height
        )
        
        print(f"     - 目标位置: ({case['target_x']}, {case['target_y']})")
        print(f"     - 准星位置: ({case['crosshair_x']}, {case['crosshair_y']})")
        print(f"     - 角度偏移: {angle_offset:.3f}°")
        print(f"     - 是否对齐: {is_aligned}")
        print(f"     - 预期结果: {case['expected_aligned']}")
        
        if is_aligned == case['expected_aligned']:
            print(f"     ✅ 测试通过")
        else:
            print(f"     ❌ 测试失败")
    
    # 4. 测试瞄准功能集成
    print("\n4. 测试瞄准功能集成...")
    
    # 测试aim_at_target方法是否正确处理角度阈值
    test_target_x = 170
    test_target_y = 150
    test_confidence = 0.8
    test_cWidth = 160
    test_cHeight = 160
    
    print(f"   测试目标位置: ({test_target_x}, {test_target_y})")
    
    # 调用瞄准方法
    movement = aiming_system.aim_at_target(
        test_target_x, test_target_y, test_confidence,
        test_cWidth, test_cHeight,
        game_fov=game_fov, detection_size=detection_size,
        game_width=game_width, game_height=game_height
    )
    
    if movement is not None:
        move_x, move_y = movement
        print(f"   计算的移动量: ({move_x:.1f}, {move_y:.1f})")
        
        # 检查是否对齐
        is_aligned = aiming_system.is_target_aligned(
            test_target_x, test_target_y, test_cWidth, test_cHeight,
            game_fov, detection_size, game_width, game_height
        )
        
        if is_aligned and (move_x == 0 and move_y == 0):
            print("   ✅ 角度阈值对齐检查正常工作 - 目标已对齐，停止移动")
        elif not is_aligned and (move_x != 0 or move_y != 0):
            print("   ✅ 角度阈值对齐检查正常工作 - 目标未对齐，继续移动")
        else:
            print("   ⚠️  角度阈值对齐检查可能有问题")
    else:
        print("   ⚠️  瞄准方法返回None")
    
    print("\n🎯 角度阈值系统与动态跟踪系统集成测试完成！")
    
    return True

if __name__ == "__main__":
    test_angle_threshold_integration()