#!/usr/bin/env python3
"""
测试自适应校正系统的效果
对比传统固定校正因子和自适应校正的性能差异
"""

import time
import pyautogui
from adaptive_mouse_correction import AdaptiveMouseCorrection
from mouse_driver.MouseMove import initialize_mouse, ghub_move

def test_fixed_correction(movements, correction_factor=0.62):
    """测试固定校正因子的性能"""
    print(f"\n🔧 测试固定校正因子 ({correction_factor})")
    print("=" * 50)
    
    if not initialize_mouse():
        print("❌ G-Hub鼠标初始化失败")
        return None
    
    results = []
    
    for i, (dx, dy) in enumerate(movements):
        print(f"测试 {i+1}/{len(movements)}: 移动 ({dx}, {dy})")
        
        # 记录初始位置
        start_pos = pyautogui.position()
        
        # 应用固定校正因子
        corrected_dx = dx * correction_factor
        corrected_dy = dy * correction_factor
        
        # 执行移动
        success = ghub_move(corrected_dx, corrected_dy)
        if not success:
            print("  ❌ 移动失败")
            continue
        
        time.sleep(0.1)
        
        # 检查实际移动
        end_pos = pyautogui.position()
        actual_dx = end_pos.x - start_pos.x
        actual_dy = end_pos.y - start_pos.y
        
        # 计算误差
        error_x = actual_dx - dx
        error_y = actual_dy - dy
        total_error = (error_x**2 + error_y**2)**0.5
        
        # 计算精度
        expected_distance = (dx**2 + dy**2)**0.5
        accuracy = max(0, (1 - total_error / max(expected_distance, 1)) * 100)
        
        results.append({
            'expected': (dx, dy),
            'actual': (actual_dx, actual_dy),
            'error': (error_x, error_y),
            'total_error': total_error,
            'accuracy': accuracy
        })
        
        print(f"  期望: ({dx}, {dy})")
        print(f"  实际: ({actual_dx}, {actual_dy})")
        print(f"  误差: ({error_x:.1f}, {error_y:.1f}) = {total_error:.1f}px")
        print(f"  精度: {accuracy:.1f}%")
        
        time.sleep(0.3)
    
    return results

def test_adaptive_correction(movements):
    """测试自适应校正系统的性能"""
    print(f"\n🤖 测试自适应校正系统")
    print("=" * 50)
    
    adaptive_mouse = AdaptiveMouseCorrection()
    
    if not adaptive_mouse.initialize():
        print("❌ 自适应校正系统初始化失败")
        return None
    
    results = []
    
    for i, (dx, dy) in enumerate(movements):
        print(f"测试 {i+1}/{len(movements)}: 移动 ({dx}, {dy})")
        
        # 记录初始位置
        start_pos = pyautogui.position()
        
        # 使用自适应移动
        success = adaptive_mouse.adaptive_move(dx, dy)
        if not success:
            print("  ❌ 移动失败")
            continue
        
        time.sleep(0.1)
        
        # 检查实际移动
        end_pos = pyautogui.position()
        actual_dx = end_pos.x - start_pos.x
        actual_dy = end_pos.y - start_pos.y
        
        # 计算误差
        error_x = actual_dx - dx
        error_y = actual_dy - dy
        total_error = (error_x**2 + error_y**2)**0.5
        
        # 计算精度
        expected_distance = (dx**2 + dy**2)**0.5
        accuracy = max(0, (1 - total_error / max(expected_distance, 1)) * 100)
        
        results.append({
            'expected': (dx, dy),
            'actual': (actual_dx, actual_dy),
            'error': (error_x, error_y),
            'total_error': total_error,
            'accuracy': accuracy
        })
        
        print(f"  期望: ({dx}, {dy})")
        print(f"  实际: ({actual_dx}, {actual_dy})")
        print(f"  误差: ({error_x:.1f}, {error_y:.1f}) = {total_error:.1f}px")
        print(f"  精度: {accuracy:.1f}%")
        
        time.sleep(0.3)
    
    # 显示自适应系统的性能报告
    print(adaptive_mouse.get_performance_report())
    
    return results, adaptive_mouse

def analyze_results(fixed_results, adaptive_results):
    """分析对比结果"""
    print(f"\n📊 性能对比分析")
    print("=" * 60)
    
    if not fixed_results or not adaptive_results:
        print("❌ 缺少测试数据，无法进行对比")
        return
    
    # 固定校正因子统计
    fixed_errors = [r['total_error'] for r in fixed_results]
    fixed_accuracies = [r['accuracy'] for r in fixed_results]
    fixed_perfect = sum(1 for e in fixed_errors if e <= 2)
    
    fixed_avg_error = sum(fixed_errors) / len(fixed_errors)
    fixed_avg_accuracy = sum(fixed_accuracies) / len(fixed_accuracies)
    fixed_perfect_rate = fixed_perfect / len(fixed_results) * 100
    
    # 自适应校正统计
    adaptive_errors = [r['total_error'] for r in adaptive_results]
    adaptive_accuracies = [r['accuracy'] for r in adaptive_results]
    adaptive_perfect = sum(1 for e in adaptive_errors if e <= 2)
    
    adaptive_avg_error = sum(adaptive_errors) / len(adaptive_errors)
    adaptive_avg_accuracy = sum(adaptive_accuracies) / len(adaptive_accuracies)
    adaptive_perfect_rate = adaptive_perfect / len(adaptive_results) * 100
    
    # 显示对比结果
    print(f"{'指标':<15} {'固定校正':<12} {'自适应校正':<12} {'改进':<10}")
    print("-" * 60)
    print(f"{'平均误差':<15} {fixed_avg_error:<12.2f} {adaptive_avg_error:<12.2f} {adaptive_avg_error-fixed_avg_error:+.2f}")
    print(f"{'平均精度':<15} {fixed_avg_accuracy:<12.1f}% {adaptive_avg_accuracy:<12.1f}% {adaptive_avg_accuracy-fixed_avg_accuracy:+.1f}%")
    print(f"{'完美精度率':<15} {fixed_perfect_rate:<12.1f}% {adaptive_perfect_rate:<12.1f}% {adaptive_perfect_rate-fixed_perfect_rate:+.1f}%")
    
    # 稳定性分析
    import statistics
    fixed_std = statistics.stdev(fixed_errors) if len(fixed_errors) > 1 else 0
    adaptive_std = statistics.stdev(adaptive_errors) if len(adaptive_errors) > 1 else 0
    
    print(f"{'误差标准差':<15} {fixed_std:<12.2f} {adaptive_std:<12.2f} {adaptive_std-fixed_std:+.2f}")
    
    # 结论
    print(f"\n🎯 结论:")
    if adaptive_avg_error < fixed_avg_error:
        print("✅ 自适应校正在平均误差方面表现更好")
    else:
        print("⚠️ 自适应校正在平均误差方面需要改进")
    
    if adaptive_std < fixed_std:
        print("✅ 自适应校正具有更好的稳定性")
    else:
        print("⚠️ 自适应校正的稳定性需要改进")
    
    if adaptive_perfect_rate > fixed_perfect_rate:
        print("✅ 自适应校正的完美精度率更高")
    else:
        print("⚠️ 自适应校正的完美精度率需要提升")

def main():
    """主测试函数"""
    print("🎯 G-Hub鼠标校正系统对比测试")
    print("=" * 60)
    
    # 定义测试移动序列 (包含各种类型的移动)
    test_movements = [
        # 小距离移动 (1-5像素)
        (1, 0), (0, 1), (2, 2), (-3, 0), (0, -3),
        (5, 0), (0, 5), (-5, 0), (0, -5),
        
        # 中等距离移动 (6-20像素)
        (10, 0), (0, 10), (-10, 0), (0, -10),
        (15, 15), (-15, -15), (20, 0), (0, -20),
        
        # 大距离移动 (21+像素)
        (30, 0), (0, 30), (-30, 0), (0, -30),
        (25, 25), (-25, -25),
        
        # 混合移动
        (7, 3), (-8, 12), (13, -7), (-6, -14)
    ]
    
    print(f"测试移动序列: {len(test_movements)} 个移动")
    print("包含小距离、中等距离、大距离和混合移动")
    
    # 等待用户准备
    input("\n按回车键开始测试...")
    
    # 测试固定校正因子
    fixed_results = test_fixed_correction(test_movements, 0.62)
    
    if fixed_results:
        print(f"\n⏱️ 等待5秒后开始自适应测试...")
        time.sleep(5)
        
        # 测试自适应校正
        adaptive_results, adaptive_mouse = test_adaptive_correction(test_movements)
        
        if adaptive_results:
            # 分析对比结果
            analyze_results(fixed_results, adaptive_results)
            
            # 保存自适应校正的配置
            adaptive_mouse.save_calibration("test_adaptive_calibration.json")
            print(f"\n💾 自适应校正配置已保存")
        else:
            print("❌ 自适应校正测试失败")
    else:
        print("❌ 固定校正测试失败")
    
    print(f"\n🏁 测试完成!")

if __name__ == "__main__":
    main()