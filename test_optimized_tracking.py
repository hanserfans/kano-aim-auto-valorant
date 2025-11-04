"""
测试优化的头部跟踪系统
验证时序控制和边界限制功能
"""

import time
import threading
from dynamic_tracking_system import AdaptiveAimingSystem

def test_frame_based_tracking():
    """测试基于帧的跟踪"""
    print("🧪 测试基于帧的跟踪系统")
    print("=" * 50)
    
    # 创建自适应瞄准系统
    aiming_system = AdaptiveAimingSystem(movement_amp=0.5)
    aiming_system.optimized_tracking = True
    
    print(f"✅ 优化跟踪: {aiming_system.optimized_tracking}")
    print(f"✅ 边界边距: {aiming_system.boundary_margin}px")
    print(f"✅ 最大单次移动: {aiming_system.max_single_move}px")
    print(f"✅ 跟踪平滑度: {aiming_system.tracking_smoothness}")
    print()
    
    # 测试场景1：正常跟踪
    print("📋 场景1：正常跟踪")
    print("-" * 30)
    
    # 开始帧处理
    aiming_system.start_frame_processing()
    
    # 在帧处理期间尝试瞄准（应该被暂存）
    result1 = aiming_system.aim_at_target(170, 150, 0.9)
    print(f"帧处理中的瞄准结果: {result1}")
    
    # 结束帧处理
    aiming_system.end_frame_processing()
    
    # 正常瞄准（应该正常处理）
    result2 = aiming_system.aim_at_target(170, 150, 0.9)
    print(f"正常瞄准结果: {result2}")
    print()
    
    # 测试场景2：边界检查
    print("📋 场景2：边界检查")
    print("-" * 30)
    
    # 测试边界内的目标
    safe_targets = [
        (160, 160),  # 中心
        (50, 50),    # 边界内
        (270, 270),  # 边界内
    ]
    
    for target_x, target_y in safe_targets:
        is_safe = aiming_system._is_within_safe_bounds(target_x, target_y)
        result = aiming_system.aim_at_target(target_x, target_y, 0.8)
        print(f"目标 ({target_x}, {target_y}): 安全={is_safe}, 结果={result}")
    
    print()
    
    # 测试边界外的目标
    unsafe_targets = [
        (10, 10),    # 太靠近边界
        (310, 310),  # 太靠近边界
        (5, 160),    # 左边界外
        (315, 160),  # 右边界外
    ]
    
    for target_x, target_y in unsafe_targets:
        is_safe = aiming_system._is_within_safe_bounds(target_x, target_y)
        result = aiming_system.aim_at_target(target_x, target_y, 0.8)
        print(f"目标 ({target_x}, {target_y}): 安全={is_safe}, 结果={result}")
    
    print()
    
    # 测试场景3：移动限制
    print("📋 场景3：移动限制")
    print("-" * 30)
    
    # 测试大幅移动（应该被限制）
    large_movement_targets = [
        (50, 50),    # 大幅移动
        (270, 270),  # 大幅移动
        (100, 220),  # 中等移动
    ]
    
    for target_x, target_y in large_movement_targets:
        result = aiming_system.aim_at_target(target_x, target_y, 0.9)
        if result:
            move_x, move_y = result
            print(f"目标 ({target_x}, {target_y}): 移动=({move_x}, {move_y}), 限制检查: X={abs(move_x) <= aiming_system.max_single_move}, Y={abs(move_y) <= aiming_system.max_single_move}")
        else:
            print(f"目标 ({target_x}, {target_y}): 无移动")
    
    print()

def test_timing_control():
    """测试时序控制"""
    print("🧪 测试时序控制")
    print("=" * 50)
    
    aiming_system = AdaptiveAimingSystem(movement_amp=0.5)
    aiming_system.optimized_tracking = True
    
    def simulate_frame_processing():
        """模拟帧处理"""
        print("🎬 开始模拟帧处理...")
        aiming_system.start_frame_processing()
        time.sleep(0.1)  # 模拟处理时间
        aiming_system.end_frame_processing()
        print("🎬 帧处理完成")
    
    # 启动帧处理线程
    frame_thread = threading.Thread(target=simulate_frame_processing)
    frame_thread.start()
    
    # 在帧处理期间尝试多次瞄准
    time.sleep(0.02)  # 等待帧处理开始
    
    print("🎯 在帧处理期间尝试瞄准...")
    for i in range(3):
        result = aiming_system.aim_at_target(160 + i*10, 160 + i*10, 0.8)
        print(f"尝试 {i+1}: 结果={result}")
        time.sleep(0.01)
    
    # 等待帧处理完成
    frame_thread.join()
    
    # 帧处理完成后再次尝试
    print("🎯 帧处理完成后尝试瞄准...")
    result = aiming_system.aim_at_target(180, 180, 0.9)
    print(f"最终结果: {result}")
    print()

def test_static_aiming():
    """测试静态瞄准模式"""
    print("🎯 测试静态瞄准模式")
    print("=" * 50)
    
    target_x, target_y = 180, 150
    
    print("📋 测试静态瞄准")
    print("-" * 30)
    
    aiming_system = AdaptiveAimingSystem(movement_amp=0.5)
    aiming_system.optimized_tracking = True
    
    # 测试正常瞄准
    result = aiming_system.aim_at_target(target_x, target_y, 0.9)
    print(f"瞄准结果: {result}")
    
    # 测试边界限制
    if result:
        move_x, move_y = result
        within_limits = (abs(move_x) <= aiming_system.max_single_move and 
                       abs(move_y) <= aiming_system.max_single_move)
        print(f"移动限制检查: {'✅ 通过' if within_limits else '❌ 失败'}")
    
    print("✅ 静态瞄准测试完成\n")

def main():
    """主测试函数"""
    print("🚀 开始优化头部跟踪系统测试")
    print("=" * 60)
    print()
    
    try:
        # 测试基于帧的跟踪
        test_frame_based_tracking()
        
        # 测试时序控制
        test_timing_control()
        
        # 测试静态瞄准模式
        test_static_aiming()
        
        print("✅ 所有测试完成！")
        
    except Exception as e:
        print(f"❌ 测试过程中出现错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()