#!/usr/bin/env python3
"""
测试 aim_at_target 方法的准星位置参数传递
"""

from dynamic_tracking_system import get_aiming_system

def test_aim_at_target_crosshair():
    """测试 aim_at_target 方法是否正确接收和使用准星位置参数"""
    print("🧪 测试 aim_at_target 方法的准星位置参数")
    print("=" * 60)
    
    # 获取瞄准系统
    aiming_system = get_aiming_system()
    
    # 测试用例 1: 使用默认准星位置 (160, 160)
    print("\n📋 测试用例 1: 默认准星位置")
    print("调用: aim_at_target(100.0, 100.0, 0.8)")
    result1 = aiming_system.aim_at_target(
        target_x=100.0,
        target_y=100.0,
        confidence=0.8
    )
    print(f"结果: {result1}")
    
    # 测试用例 2: 明确指定准星位置 (160, 160)
    print("\n📋 测试用例 2: 明确指定准星位置 (160, 160)")
    print("调用: aim_at_target(100.0, 100.0, 0.8, 160, 160, ...)")
    result2 = aiming_system.aim_at_target(
        target_x=100.0,
        target_y=100.0,
        confidence=0.8,
        crosshair_x=160,
        crosshair_y=160,
        game_fov=103.0,
        detection_size=320,
        game_width=2560,
        game_height=1600
    )
    print(f"结果: {result2}")
    
    # 测试用例 3: 使用不同的准星位置 (200, 150)
    print("\n📋 测试用例 3: 自定义准星位置 (200, 150)")
    print("调用: aim_at_target(100.0, 100.0, 0.8, 200, 150, ...)")
    result3 = aiming_system.aim_at_target(
        target_x=100.0,
        target_y=100.0,
        confidence=0.8,
        crosshair_x=200,
        crosshair_y=150,
        game_fov=103.0,
        detection_size=320,
        game_width=2560,
        game_height=1600
    )
    print(f"结果: {result3}")
    
    print("\n🎉 测试完成！")

if __name__ == "__main__":
    test_aim_at_target_crosshair()