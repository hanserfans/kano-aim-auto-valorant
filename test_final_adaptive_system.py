#!/usr/bin/env python3
"""
最终的自适应校正系统测试
验证集成到MouseMove.py中的改进自适应校正系统
"""

import time
import pyautogui
from mouse_driver.MouseMove import (
    initialize_mouse, 
    ghub_move, 
    get_adaptive_correction_report,
    set_adaptive_correction,
    save_adaptive_calibration
)

def test_integrated_adaptive_system():
    """测试集成的自适应校正系统"""
    print("🎯 测试集成的自适应校正系统")
    print("=" * 60)
    
    # 初始化鼠标
    if not initialize_mouse():
        print("❌ 鼠标初始化失败")
        return False
    
    print("✅ 鼠标初始化成功")
    
    # 定义测试移动序列
    test_movements = [
        # 小距离精确移动
        (1, 0), (0, 1), (-1, 0), (0, -1),
        (2, 2), (-2, -2), (3, 0), (0, -3),
        (5, 0), (0, 5), (-5, 0), (0, -5),
        
        # 中等距离移动
        (10, 0), (0, 10), (-10, 0), (0, -10),
        (15, 15), (-15, -15),
        
        # 大距离移动
        (20, 0), (0, 20), (-20, 0), (0, -20),
        
        # 混合移动
        (7, 3), (-8, 12), (13, -7), (-6, -14)
    ]
    
    print(f"测试移动序列: {len(test_movements)} 个移动")
    
    # 等待用户准备
    input("\n按回车键开始测试...")
    
    # 执行测试
    successful_moves = 0
    accurate_moves = 0
    total_error = 0
    
    for i, (dx, dy) in enumerate(test_movements):
        print(f"\n测试 {i+1}/{len(test_movements)}: 移动 ({dx}, {dy})")
        
        # 记录初始位置
        start_pos = pyautogui.position()
        
        # 执行移动
        success = ghub_move(dx, dy)
        
        if success:
            successful_moves += 1
            time.sleep(0.1)
            
            # 检查实际移动
            end_pos = pyautogui.position()
            actual_dx = end_pos.x - start_pos.x
            actual_dy = end_pos.y - start_pos.y
            
            # 计算误差
            error_x = actual_dx - dx
            error_y = actual_dy - dy
            movement_error = (error_x**2 + error_y**2)**0.5
            total_error += movement_error
            
            # 判断是否精确
            if movement_error <= 2:
                accurate_moves += 1
                accuracy_status = "✅ 精确"
            elif movement_error <= 5:
                accuracy_status = "🟡 良好"
            else:
                accuracy_status = "❌ 偏差较大"
            
            print(f"  期望: ({dx}, {dy})")
            print(f"  实际: ({actual_dx}, {actual_dy})")
            print(f"  误差: {movement_error:.1f}px {accuracy_status}")
        else:
            print("  ❌ 移动失败")
        
        time.sleep(0.3)
    
    # 计算总体统计
    success_rate = successful_moves / len(test_movements) * 100
    accuracy_rate = accurate_moves / len(test_movements) * 100
    avg_error = total_error / successful_moves if successful_moves > 0 else 0
    
    print(f"\n📊 测试结果统计")
    print("=" * 40)
    print(f"总移动次数: {len(test_movements)}")
    print(f"成功移动: {successful_moves}")
    print(f"精确移动: {accurate_moves}")
    print(f"成功率: {success_rate:.1f}%")
    print(f"精确率: {accuracy_rate:.1f}%")
    print(f"平均误差: {avg_error:.2f}px")
    
    # 显示自适应校正系统报告
    print(f"\n" + get_adaptive_correction_report())
    
    # 保存校准数据
    if save_adaptive_calibration("final_adaptive_calibration.json"):
        print("💾 校准数据已保存")
    
    return True

def test_adaptive_vs_fixed():
    """对比自适应校正和固定校正的性能"""
    print("\n🔄 对比测试: 自适应校正 vs 固定校正")
    print("=" * 60)
    
    # 测试移动
    test_moves = [(10, 0), (0, 10), (-10, 0), (0, -10), (5, 5), (-5, -5)]
    
    # 测试固定校正
    print("\n🔧 测试固定校正模式")
    set_adaptive_correction(False)
    
    fixed_results = []
    for dx, dy in test_moves:
        start_pos = pyautogui.position()
        success = ghub_move(dx, dy)
        if success:
            time.sleep(0.1)
            end_pos = pyautogui.position()
            actual_dx = end_pos.x - start_pos.x
            actual_dy = end_pos.y - start_pos.y
            error = ((actual_dx - dx)**2 + (actual_dy - dy)**2)**0.5
            fixed_results.append(error)
            print(f"  移动({dx},{dy}): 误差 {error:.1f}px")
        time.sleep(0.3)
    
    # 测试自适应校正
    print("\n🤖 测试自适应校正模式")
    set_adaptive_correction(True)
    
    adaptive_results = []
    for dx, dy in test_moves:
        start_pos = pyautogui.position()
        success = ghub_move(dx, dy)
        if success:
            time.sleep(0.1)
            end_pos = pyautogui.position()
            actual_dx = end_pos.x - start_pos.x
            actual_dy = end_pos.y - start_pos.y
            error = ((actual_dx - dx)**2 + (actual_dy - dy)**2)**0.5
            adaptive_results.append(error)
            print(f"  移动({dx},{dy}): 误差 {error:.1f}px")
        time.sleep(0.3)
    
    # 对比结果
    if fixed_results and adaptive_results:
        fixed_avg = sum(fixed_results) / len(fixed_results)
        adaptive_avg = sum(adaptive_results) / len(adaptive_results)
        
        print(f"\n📊 对比结果")
        print(f"固定校正平均误差: {fixed_avg:.2f}px")
        print(f"自适应校正平均误差: {adaptive_avg:.2f}px")
        print(f"改进幅度: {fixed_avg - adaptive_avg:+.2f}px")
        
        if adaptive_avg < fixed_avg:
            print("✅ 自适应校正表现更好")
        else:
            print("⚠️ 固定校正表现更好")

def main():
    """主测试函数"""
    print("🎯 最终自适应校正系统验证测试")
    print("=" * 60)
    
    try:
        # 主要测试
        test_integrated_adaptive_system()
        
        # 对比测试
        test_adaptive_vs_fixed()
        
        print(f"\n🏁 所有测试完成!")
        
    except KeyboardInterrupt:
        print(f"\n⏹️ 测试被用户中断")
    except Exception as e:
        print(f"\n❌ 测试过程中发生错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()