#!/usr/bin/env python3
"""
测试移动逻辑是否正常工作
验证修复扳机系统后，瞄准和移动功能仍然正常
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from dynamic_tracking_system import AdaptiveAimingSystem, get_aiming_system
from coordinate_system import get_coordinate_system
from auto_trigger_system import AutoTriggerSystem

def test_movement_logic():
    """测试移动逻辑"""
    print("🎯 测试移动逻辑")
    print("=" * 60)
    
    # 初始化系统
    coord_system = get_coordinate_system(
        detection_size=320,
        game_width=2560,
        game_height=1600,
        game_fov=103.0
    )
    aiming_system = get_aiming_system()
    trigger_system = AutoTriggerSystem()
    
    # 设置游戏参数
    game_width = 2560
    game_height = 1600
    detection_size = 320
    detection_center_pixel = (160, 160)  # 像素坐标
    detection_center_norm = (0.5, 0.5)  # 归一化坐标
    
    print(f"🎮 游戏分辨率: {game_width}x{game_height}")
    print(f"🔍 检测区域大小: {detection_size}x{detection_size}")
    print(f"📍 检测中心: {detection_center_pixel} (像素), {detection_center_norm} (归一化)")
    print()
    
    # 测试场景1：目标需要大幅移动
    print("📍 测试场景1：目标需要大幅移动")
    target_x, target_y = 96, 96  # 像素坐标 (0.3 * 320)
    
    print(f"   目标像素坐标: ({target_x}, {target_y})")
    print(f"   检测中心: {detection_center_pixel}")
    print(f"   坐标偏移: ({target_x - detection_center_pixel[0]}, {target_y - detection_center_pixel[1]})")
    
    # 计算移动
    movement = aiming_system.aim_at_target(
        target_x, target_y, 0.9, detection_center_pixel[0], detection_center_pixel[1],
        game_fov=103.0, detection_size=detection_size,
        game_width=game_width, game_height=game_height
    )
    
    print(f"   🖱️ 计算的移动量: {movement}")
    
    if movement and (movement[0] != 0 or movement[1] != 0):
        print("   ✅ 成功：需要移动时正确计算了移动量！")
    else:
        print("   ❌ 失败：应该计算移动量但没有！")
    
    print()
    
    # 测试场景2：目标需要小幅移动
    print("📍 测试场景2：目标需要小幅移动")
    target_x, target_y = 154, 166  # 像素坐标 (0.48*320, 0.52*320)
    
    print(f"   目标像素坐标: ({target_x}, {target_y})")
    print(f"   检测中心: {detection_center_pixel}")
    print(f"   坐标偏移: ({target_x - detection_center_pixel[0]}, {target_y - detection_center_pixel[1]})")
    
    # 计算移动
    movement = aiming_system.aim_at_target(
        target_x, target_y, 0.9, detection_center_pixel[0], detection_center_pixel[1],
        game_fov=103.0, detection_size=detection_size,
        game_width=game_width, game_height=game_height
    )
    
    print(f"   🖱️ 计算的移动量: {movement}")
    
    if movement and (movement[0] != 0 or movement[1] != 0):
        print("   ✅ 成功：需要小幅移动时正确计算了移动量！")
    else:
        print("   ❌ 失败：应该计算移动量但没有！")
    
    print()
    
    # 测试场景3：目标完美对齐（不需要移动）
    print("📍 测试场景3：目标完美对齐（不需要移动）")
    target_x, target_y = 160, 160  # 像素坐标 (0.5*320)
    
    print(f"   目标像素坐标: ({target_x}, {target_y})")
    print(f"   检测中心: {detection_center_pixel}")
    print(f"   坐标偏移: ({target_x - detection_center_pixel[0]}, {target_y - detection_center_pixel[1]})")
    
    # 计算移动
    movement = aiming_system.aim_at_target(
        target_x, target_y, 0.9, detection_center_pixel[0], detection_center_pixel[1],
        game_fov=103.0, detection_size=detection_size,
        game_width=game_width, game_height=game_height
    )
    
    print(f"   🖱️ 计算的移动量: {movement}")
    
    if movement is None or (movement[0] == 0 and movement[1] == 0):
        print("   ✅ 成功：完美对齐时正确返回无需移动！")
    else:
        print("   ❌ 失败：完美对齐时不应该有移动量！")
    
    print()
    
    # 测试场景4：验证扳机系统和移动系统的协调工作
    print("📍 测试场景4：验证扳机和移动系统协调工作")
    
    # 模拟main_onnx.py中的逻辑
    test_cases = [
        ("完美对齐", 160, 160),
        ("轻微偏移", 161, 159),
        ("需要移动", 166, 154)
    ]
    
    for case_name, tx, ty in test_cases:
        print(f"   🔍 {case_name}: ({tx}, {ty})")
        
        # 计算移动
        movement = aiming_system.aim_at_target(
            tx, ty, 0.9, detection_center_pixel[0], detection_center_pixel[1],
            game_fov=103.0, detection_size=detection_size,
            game_width=game_width, game_height=game_height
        )
        
        # 测试扳机系统 (需要归一化坐标)
        tx_norm, ty_norm = tx / 320, ty / 320
        trigger_fired = trigger_system.check_and_fire(
            tx_norm, ty_norm, detection_center_norm, 0,
            game_fov=103.0, detection_size=detection_size,
            game_width=game_width, game_height=game_height
        )
        
        print(f"     移动量: {movement}")
        print(f"     扳机触发: {'是' if trigger_fired else '否'}")
        
        # 等待冷却
        import time
        time.sleep(0.5)
    
    print()
    print("=" * 60)
    print("🎯 移动逻辑测试完成！")
    print("=" * 60)

if __name__ == "__main__":
    test_movement_logic()