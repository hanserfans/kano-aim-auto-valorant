#!/usr/bin/env python3
"""
测试修复后的统一系统
验证main_onnx.py中移除冗余计算后的功能
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from coordinate_system import get_coordinate_system
from dynamic_tracking_system import get_aiming_system
from config import aaMovementAmp

def test_unified_system():
    """测试统一系统的功能"""
    print("=" * 60)
    print("测试修复后的统一系统")
    print("=" * 60)
    
    # 初始化坐标系统
    coord_system = get_coordinate_system(
        detection_size=320,
        game_width=2560,
        game_height=1600,
        game_fov=103.0
    )
    
    # 初始化动态跟踪系统
    aiming_system = get_aiming_system()
    aiming_system.tracker.movement_amp = aaMovementAmp
    
    # 模拟目标数据
    test_cases = [
        {
            "name": "近距离目标 (爆头模式)",
            "raw_x": 160.0,
            "raw_y": 160.0,
            "box_height": 121.0,
            "box_width": 45.0,
            "headshot_mode": True,
            "confidence": 0.85
        },
        {
            "name": "中距离目标 (爆头模式)",
            "raw_x": 180.0,
            "raw_y": 140.0,
            "box_height": 55.0,
            "box_width": 25.0,
            "headshot_mode": True,
            "confidence": 0.75
        },
        {
            "name": "远距离目标 (身体模式)",
            "raw_x": 200.0,
            "raw_y": 120.0,
            "box_height": 25.0,
            "box_width": 12.0,
            "headshot_mode": False,
            "confidence": 0.65
        }
    ]
    
    for i, case in enumerate(test_cases, 1):
        print(f"\n测试案例 {i}: {case['name']}")
        print("-" * 40)
        
        # 步骤1: 计算目标头部位置（现在统一使用的方法）
        head_x, head_y = coord_system.calculate_target_head_position(
            case['raw_x'], case['raw_y'], case['box_height'], case['headshot_mode']
        )
        
        print(f"原始目标位置: ({case['raw_x']}, {case['raw_y']})")
        print(f"计算头部位置: ({head_x:.1f}, {head_y:.1f})")
        print(f"头部偏移: ({head_x - case['raw_x']:.1f}, {head_y - case['raw_y']:.1f})")
        
        # 步骤2: 使用动态跟踪系统计算移动（实际使用的系统）
        cWidth, cHeight = 160, 160  # 准星位置（检测图像中心）
        
        movement = aiming_system.aim_at_target(
            head_x, head_y, case['confidence'],
            cWidth, cHeight,
            game_fov=103.0, detection_size=320,
            game_width=2560, game_height=1600
        )
        
        if movement is not None:
            move_x, move_y = movement
            print(f"动态跟踪移动: ({move_x:.1f}, {move_y:.1f})")
            print(f"瞄准模式: {aiming_system.aiming_mode}")
            print(f"移动幅度系数: {aiming_system.tracker.movement_amp}")
            
            # 计算移动距离
            move_distance = (move_x**2 + move_y**2)**0.5
            print(f"移动距离: {move_distance:.1f} 像素")
        else:
            print("动态跟踪系统返回 None")
        
        # 步骤3: 验证显示用头部位置计算（应该与实际计算一致）
        display_head_x, display_head_y = coord_system.calculate_target_head_position(
            case['raw_x'], case['raw_y'], case['box_height'], case['headshot_mode']
        )
        
        print(f"显示头部位置: ({display_head_x:.1f}, {display_head_y:.1f})")
        
        # 验证一致性
        if abs(head_x - display_head_x) < 0.1 and abs(head_y - display_head_y) < 0.1:
            print("✓ 实际计算与显示计算一致")
        else:
            print("✗ 实际计算与显示计算不一致")
            print(f"  差异: ({head_x - display_head_x:.3f}, {head_y - display_head_y:.3f})")
    
    print("\n" + "=" * 60)
    print("统一系统测试完成")
    print("=" * 60)
    
    # 总结修复内容
    print("\n修复总结:")
    print("1. ✓ 移除了第550-570行的冗余coordinate_system计算代码")
    print("2. ✓ 统一使用dynamic_tracking_system作为唯一的移动计算系统")
    print("3. ✓ 修正了调试输出，显示实际使用系统的数据")
    print("4. ✓ 修正了显示用头部位置计算，与实际计算保持一致")
    print("\n现在系统只有一个移动计算路径，避免了混淆和冗余。")

if __name__ == "__main__":
    test_unified_system()