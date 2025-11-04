#!/usr/bin/env python3
"""
测试调试信息输出
验证新增的详细调试信息是否正确显示
"""

from dynamic_tracking_system import AdaptiveAimingSystem

def test_debug_output():
    """测试调试信息输出"""
    print("=" * 60)
    print("🔍 测试调试信息输出")
    print("=" * 60)
    
    # 创建瞄准系统实例
    aiming_system = AdaptiveAimingSystem()
    
    # 启用优化跟踪 - 精确版本
    aiming_system.optimized_tracking = True
    aiming_system.tracking_smoothness = 0.95  # 提高平滑度
    aiming_system.max_single_move = 120  # 增加最大移动距离以支持精确瞄准
    
    print("\n📋 瞄准系统配置:")
    print(f"  优化跟踪: {aiming_system.optimized_tracking}")
    print(f"  平滑度: {aiming_system.tracking_smoothness}")
    print(f"  最大单次移动: {aiming_system.max_single_move}px")
    
    # 测试场景1: 目标在右上方（使用检测尺寸坐标）
    print("\n" + "="*50)
    print("🎯 测试场景1: 目标在右上方")
    print("="*50)
    
    result = aiming_system.aim_at_target(
        target_x=200.0,
        target_y=100.0,
        crosshair_x=160.0,
        crosshair_y=160.0,
        confidence=0.9,
        game_fov=103.0,
        detection_size=320,
        game_width=2560,
        game_height=1600
    )
    
    print(f"\n✅ 场景1结果: {result}")
    
    # 测试场景2: 目标在左下方
    print("\n" + "="*50)
    print("🎯 测试场景2: 目标在左下方")
    print("="*50)
    
    result = aiming_system.aim_at_target(
        target_x=100.0,
        target_y=250.0,
        crosshair_x=160.0,
        crosshair_y=160.0,
        confidence=0.85,
        game_fov=103.0,
        detection_size=320,
        game_width=2560,
        game_height=1600
    )
    
    print(f"\n✅ 场景2结果: {result}")
    
    # 测试场景3: 目标很近（小移动）
    print("\n" + "="*50)
    print("🎯 测试场景3: 目标很近（小移动）")
    print("="*50)
    
    result = aiming_system.aim_at_target(
        target_x=170.0,
        target_y=170.0,
        crosshair_x=160.0,
        crosshair_y=160.0,
        confidence=0.95,
        game_fov=103.0,
        detection_size=320,
        game_width=2560,
        game_height=1600
    )
    
    print(f"\n✅ 场景3结果: {result}")
    
    # 测试场景4: 大距离移动（会被限制）
    print("\n" + "="*50)
    print("🎯 测试场景4: 大距离移动（会被限制）")
    print("="*50)
    
    result = aiming_system.aim_at_target(
        target_x=280.0,
        target_y=50.0,
        crosshair_x=160.0,
        crosshair_y=160.0,
        confidence=0.8,
        game_fov=103.0,
        detection_size=320,
        game_width=2560,
        game_height=1600
    )
    
    print(f"\n✅ 场景4结果: {result}")
    
    print("\n" + "="*60)
    print("🎉 调试信息输出测试完成")
    print("="*60)

if __name__ == "__main__":
    test_debug_output()