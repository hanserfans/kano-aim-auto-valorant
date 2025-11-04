#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试扳机系统修复 - 验证对齐时能正常开火
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from auto_trigger_system import get_trigger_system
from coordinate_system import CoordinateSystem

def test_trigger_when_aligned():
    """测试目标对齐时的扳机系统行为"""
    print("=" * 60)
    print("🔥 测试扳机系统修复 - 对齐时开火测试")
    print("=" * 60)
    
    # 初始化系统（使用与main_onnx.py相同的参数）
    trigger_system = get_trigger_system()
    coord_system = CoordinateSystem(
        game_width=2560, game_height=1600, 
        detection_size=320, game_fov=103.0
    )
    
    print(f"✅ 扳机系统状态: {'启用' if trigger_system.enabled else '禁用'}")
    print(f"✅ 使用角度阈值: {'是' if trigger_system.use_angle_threshold else '否'}")
    print(f"✅ 角度阈值: {trigger_system.angle_threshold:.3f}°")
    print(f"✅ 精确角度阈值: {trigger_system.precise_angle_threshold:.3f}°")
    print()
    
    # 测试场景1：目标完美对齐（准星中心）
    print("📍 测试场景1：目标完美对齐（准星中心）")
    # 直接使用检测中心的归一化坐标
    target_x, target_y = 0.5, 0.5  # 检测框中心的归一化坐标
    detection_center = (0.5, 0.5)
    
    print(f"   目标归一化坐标: ({target_x}, {target_y})")
    print(f"   检测中心: {detection_center}")
    print(f"   坐标偏移: ({target_x - detection_center[0]}, {target_y - detection_center[1]})")
    
    # 检查扳机系统
    trigger_fired = trigger_system.check_and_fire(
        target_x, target_y, detection_center, 0,  # 头部偏移为0
        game_fov=103.0, detection_size=320, 
        game_width=2560, game_height=1600
    )
    
    print(f"   🔥 扳机触发: {'是' if trigger_fired else '否'}")
    if trigger_fired:
        print("   ✅ 成功：目标对齐时扳机系统正常触发！")
    else:
        print("   ❌ 失败：目标对齐时扳机系统未触发")
    
    print()
    
    # 测试场景2：目标轻微偏移（在精确阈值内）
    print("📍 测试场景2：目标轻微偏移（在精确阈值内）")
    # 使用很小的偏移，应该在0.200°阈值内
    target_x, target_y = 0.502, 0.498  # 轻微偏移
    
    print(f"   目标归一化坐标: ({target_x}, {target_y})")
    print(f"   检测中心: {detection_center}")
    print(f"   坐标偏移: ({target_x - detection_center[0]}, {target_y - detection_center[1]})")
    
    # 等待冷却时间
    import time
    time.sleep(0.5)
    
    trigger_fired = trigger_system.check_and_fire(
        target_x, target_y, detection_center, 0,
        game_fov=103.0, detection_size=320, 
        game_width=2560, game_height=1600
    )
    
    print(f"   🔥 扳机触发: {'是' if trigger_fired else '否'}")
    if trigger_fired:
        print("   ✅ 成功：轻微偏移时扳机系统正常触发！")
    else:
        print("   ⚠️  轻微偏移时扳机系统未触发（可能需要调整阈值）")
    
    print()
    
    # 测试场景3：目标明显偏移（超出阈值）
    print("📍 测试场景3：目标明显偏移（超出阈值）")
    # 使用明显的偏移，应该超出0.300°阈值
    target_x, target_y = 0.52, 0.48  # 明显偏移
    
    print(f"   目标归一化坐标: ({target_x}, {target_y})")
    print(f"   检测中心: {detection_center}")
    print(f"   坐标偏移: ({target_x - detection_center[0]}, {target_y - detection_center[1]})")
    
    # 等待冷却时间
    time.sleep(0.5)
    
    trigger_fired = trigger_system.check_and_fire(
        target_x, target_y, detection_center, 0,
        game_fov=103.0, detection_size=320, 
        game_width=2560, game_height=1600
    )
    
    print(f"   🔥 扳机触发: {'是' if trigger_fired else '否'}")
    if not trigger_fired:
        print("   ✅ 成功：明显偏移时扳机系统正确不触发！")
    else:
        print("   ❌ 失败：明显偏移时扳机系统错误触发")
    
    print()
    
    # 显示扳机系统统计
    print("📊 扳机系统统计:")
    print(f"   总触发次数: {trigger_system.total_triggers}")
    print(f"   总射击次数: {trigger_system.total_shots}")
    print(f"   当前冷却状态: {'冷却中' if trigger_system.is_on_cooldown() else '就绪'}")
    
    print()
    print("=" * 60)
    print("🎯 测试完成！")
    print("=" * 60)

if __name__ == "__main__":
    test_trigger_when_aligned()