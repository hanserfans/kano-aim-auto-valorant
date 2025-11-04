#!/usr/bin/env python3
"""
测试智能自适应移动系统集成
"""

def test_adaptive_movement_integration():
    """测试自适应移动系统集成"""
    print("🔍 测试智能自适应移动系统集成...")
    
    # 导入主程序
    import main_onnx
    print("✅ 主程序导入成功")
    
    # 检查配置是否存在
    if hasattr(main_onnx, 'adaptive_config'):
        config = main_onnx.adaptive_config
        print("✅ 自适应移动配置已加载")
        print(f"📏 微调阈值: {config.micro_adjustment_threshold}px")
        print(f"📏 中距离阈值: {config.medium_distance_threshold}px") 
        print(f"📏 大距离阈值: {config.large_distance_threshold}px")
        print(f"🎯 大距离粗调比例: {config.large_distance_first_ratio*100}%")
        print(f"🎯 中距离粗调比例: {config.medium_distance_first_ratio*100}%")
    else:
        print("❌ 自适应移动配置未找到")
        return False
    
    # 检查系统是否可用
    if hasattr(main_onnx, 'ADAPTIVE_MOVEMENT_AVAILABLE'):
        available = main_onnx.ADAPTIVE_MOVEMENT_AVAILABLE
        print(f"📊 自适应移动系统可用性: {available}")
    else:
        print("❌ ADAPTIVE_MOVEMENT_AVAILABLE 变量未找到")
        return False
    
    # 检查系统实例
    if hasattr(main_onnx, 'adaptive_movement_system'):
        system = main_onnx.adaptive_movement_system
        if system is None:
            print("⚠️ 自适应移动系统实例为None（需要在main()函数中初始化）")
            
            # 尝试手动初始化（模拟main()函数的行为）
            try:
                from adaptive_movement_system import create_adaptive_movement_system
                
                # 创建一个模拟的move_mouse_direct函数
                def mock_move_mouse_direct(x, y):
                    print(f"模拟移动鼠标到: ({x}, {y})")
                    return True
                
                # 创建自适应移动系统
                main_onnx.adaptive_movement_system = create_adaptive_movement_system(
                    mock_move_mouse_direct, 
                    main_onnx.adaptive_config
                )
                
                print("✅ 自适应移动系统手动初始化成功")
                
                # 测试系统功能
                system = main_onnx.adaptive_movement_system
                print()
                print("🧪 测试移动分类:")
                test_distances = [10, 30, 80, 150]
                for dist in test_distances:
                    movement_type = system.classify_movement_type(dist)
                    print(f"  距离 {dist}px -> {movement_type} 移动")
                
                # 测试移动功能
                print()
                print("🧪 测试移动功能:")
                test_positions = [(100, 50), (200, 100), (50, 200)]
                for x, y in test_positions:
                    distance = (x**2 + y**2)**0.5
                    print(f"测试移动到 ({x}, {y})，距离: {distance:.1f}px")
                    success = system.adaptive_move_to_target(x, y)
                    print(f"  移动结果: {'成功' if success else '失败'}")
                
                print()
                print("📊 移动统计:")
                stats = system.get_movement_stats()
                print(f"  总移动次数: {stats['total_movements']}")
                print(f"  成功率: {stats['success_rate']*100:.1f}%")
                
                return True
                
            except Exception as e:
                print(f"❌ 手动初始化失败: {e}")
                return False
        else:
            print("✅ 自适应移动系统实例已存在")
            return True
    else:
        print("❌ adaptive_movement_system 属性未找到")
        return False

if __name__ == "__main__":
    success = test_adaptive_movement_integration()
    if success:
        print("\n🎉 智能自适应移动系统集成测试成功！")
        print("\n主要特性:")
        print("  🎯 远距离: 80%粗调 + 20%精调")
        print("  🎯 中距离: 60%粗调 + 40%精调") 
        print("  🎯 近距离: 直接微调锁定")
        print("  ⚡ 智能延迟: 粗调慢，精调快")
        print("  📊 实时统计: 监控移动效果")
    else:
        print("\n❌ 智能自适应移动系统集成测试失败")