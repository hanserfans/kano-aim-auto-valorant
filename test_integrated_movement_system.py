#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
综合移动系统集成测试
测试智能移动管理系统与主程序的集成效果
"""

import time
import sys
import os

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def mock_move_mouse_direct(x, y):
    """模拟鼠标移动函数"""
    print(f"[MOCK_MOVE] 模拟移动: ({x:.1f}, {y:.1f})")
    # 模拟Arduino限制
    constrained_x = max(-127, min(127, int(x)))
    constrained_y = max(-127, min(127, int(y)))
    if constrained_x != int(x) or constrained_y != int(y):
        print(f"[MOCK_MOVE] Arduino限制: ({int(x)}, {int(y)}) -> ({constrained_x}, {constrained_y})")
    return True

def test_integrated_movement_system():
    """测试集成的移动系统"""
    print("🧪 测试集成移动系统...")
    
    try:
        # 导入系统组件
        from intelligent_movement_manager import create_intelligent_movement_manager
        from direct_single_step_movement import create_direct_single_step_movement
        
        # 创建系统实例
        intelligent_movement_manager = create_intelligent_movement_manager(arduino_limit=127)
        direct_single_step_movement = create_direct_single_step_movement(mock_move_mouse_direct, arduino_limit=127)
        
        print("[INFO] ✅ 系统组件加载成功")
        
        # 测试场景1：正常移动
        print("\n1. 测试正常移动场景:")
        head_x, head_y = 160.0, 160.0  # 屏幕中心
        crosshair_x, crosshair_y = 100.0, 100.0  # 准星位置
        move_x, move_y = 60.0, 60.0  # 需要移动的距离
        
        # 计算最优移动
        optimal_x, optimal_y, needs_multiple = intelligent_movement_manager.calculate_optimal_movement(move_x, move_y)
        
        print(f"🧠 智能移动: 原始({move_x:.1f}, {move_y:.1f}) -> 优化({optimal_x:.1f}, {optimal_y:.1f})")
        print(f"需要多步移动: {needs_multiple}")
        
        # 开始移动
        locked_target = {'x': head_x, 'y': head_y}
        movement_id = intelligent_movement_manager.start_movement(optimal_x, optimal_y, locked_target)
        
        # 执行移动
        success = direct_single_step_movement.move_direct_to_target(optimal_x, optimal_y)
        
        # 结束移动
        intelligent_movement_manager.end_movement(movement_id, success)
        
        if success:
            print("✅ 移动成功")
        else:
            print("❌ 移动失败")
        
        # 测试场景2：大距离移动（需要分步）
        print("\n2. 测试大距离移动场景:")
        move_x, move_y = 200.0, 150.0  # 超出Arduino限制的移动
        
        optimal_x, optimal_y, needs_multiple = intelligent_movement_manager.calculate_optimal_movement(move_x, move_y)
        
        print(f"🧠 大距离移动: 原始({move_x:.1f}, {move_y:.1f}) -> 第一步({optimal_x:.1f}, {optimal_y:.1f})")
        print(f"需要多步移动: {needs_multiple}")
        
        locked_target = {'x': head_x, 'y': head_y}
        movement_id = intelligent_movement_manager.start_movement(optimal_x, optimal_y, locked_target)
        success = direct_single_step_movement.move_direct_to_target(optimal_x, optimal_y)
        intelligent_movement_manager.end_movement(movement_id, success)
        
        if success:
            print("✅ 第一步移动成功")
        else:
            print("❌ 第一步移动失败")
        
        # 测试场景3：检测丢失处理
        print("\n3. 测试检测丢失处理:")
        locked_target = {'x': head_x, 'y': head_y}
        movement_id = intelligent_movement_manager.start_movement(30, 20, locked_target)
        
        # 模拟移动期间检测丢失
        time.sleep(0.05)  # 模拟移动时间
        should_ignore = intelligent_movement_manager.should_ignore_detection_loss()
        print(f"移动期间是否忽略检测丢失: {should_ignore}")
        
        # 获取锁定的目标
        locked_target_info = intelligent_movement_manager.get_locked_target()
        if locked_target_info:
            print(f"锁定的目标位置: ({locked_target_info['x']:.1f}, {locked_target_info['y']:.1f})")
        
        intelligent_movement_manager.end_movement(movement_id, True)
        
        # 测试场景4：目标对齐
        print("\n4. 测试目标对齐场景:")
        move_x, move_y = 0.05, 0.08  # 微小移动，应该被忽略
        
        if abs(move_x) <= 0.1 and abs(move_y) <= 0.1:
            print("🎯 目标已对齐，无需移动")
        
        # 显示统计信息
        print("\n5. 系统统计信息:")
        stats = intelligent_movement_manager.get_movement_stats()
        print(f"- 总移动次数: {stats['total_movements']}")
        print(f"- 成功移动: {stats['successful_movements']}")
        print(f"- 成功率: {stats['success_rate']:.1f}%")
        print(f"- 移动期间检测丢失: {stats['detection_loss_during_movement']}")
        print(f"- 当前状态: {stats['current_state']}")
        
        print("\n✅ 集成移动系统测试完成")
        return True
        
    except ImportError as e:
        print(f"❌ 导入错误: {e}")
        return False
    except Exception as e:
        print(f"❌ 测试错误: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_movement_precision():
    """测试移动精度"""
    print("\n🎯 测试移动精度...")
    
    try:
        from intelligent_movement_manager import create_intelligent_movement_manager
        intelligent_movement_manager = create_intelligent_movement_manager(arduino_limit=127)
        
        # 测试不同距离的移动精度
        test_cases = [
            (30, 20, "小距离移动"),
            (80, 60, "中距离移动"),
            (150, 100, "大距离移动（需分步）"),
            (250, 200, "超大距离移动（需多步）")
        ]
        
        for move_x, move_y, description in test_cases:
            print(f"\n测试 {description}: ({move_x}, {move_y})")
            
            optimal_move = intelligent_movement_manager.calculate_optimal_movement(
                move_x, move_y  # 只传递两个参数
            )
            
            if optimal_move:
                optimal_x, optimal_y, needs_multiple = optimal_move
                distance = (move_x**2 + move_y**2)**0.5
                optimal_distance = (optimal_x**2 + optimal_y**2)**0.5
                
                print(f"  原始距离: {distance:.1f}px")
                print(f"  优化后距离: {optimal_distance:.1f}px")
                print(f"  优化移动: ({optimal_x:.1f}, {optimal_y:.1f})")
                
                # 检查是否在Arduino限制内
                within_limit = abs(optimal_x) <= 127 and abs(optimal_y) <= 127
                print(f"  Arduino限制内: {'✅' if within_limit else '❌'}")
        
        print("\n✅ 移动精度测试完成")
        return True
        
    except Exception as e:
        print(f"❌ 精度测试错误: {e}")
        return False

if __name__ == "__main__":
    print("🚀 开始综合移动系统测试")
    print("=" * 50)
    
    # 运行集成测试
    integration_success = test_integrated_movement_system()
    
    # 运行精度测试
    precision_success = test_movement_precision()
    
    print("\n" + "=" * 50)
    print("📊 测试结果总结:")
    print(f"- 集成测试: {'✅ 通过' if integration_success else '❌ 失败'}")
    print(f"- 精度测试: {'✅ 通过' if precision_success else '❌ 失败'}")
    
    if integration_success and precision_success:
        print("\n🎉 所有测试通过！智能移动系统已准备就绪")
    else:
        print("\n⚠️ 部分测试失败，请检查系统配置")