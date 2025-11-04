"""
方向性矫正系统测试脚本
测试每个方向的矫正精度
"""

import time
import random
from directional_correction import directional_mouse

def test_directional_precision():
    """测试方向性矫正精度"""
    print("🎯 开始方向性矫正精度测试")
    print("="*60)
    
    # 测试用例 - 按方向分组
    test_cases = {
        "X轴正方向(→)": [
            (5, 0), (10, 0), (20, 0), (30, 0), (50, 0), (75, 0), (100, 0)
        ],
        "X轴负方向(←)": [
            (-5, 0), (-10, 0), (-20, 0), (-30, 0), (-50, 0), (-75, 0), (-100, 0)
        ],
        "Y轴正方向(↓)": [
            (0, 5), (0, 10), (0, 20), (0, 30), (0, 50), (0, 75), (0, 100)
        ],
        "Y轴负方向(↑)": [
            (0, -5), (0, -10), (0, -20), (0, -30), (0, -50), (0, -75), (0, -100)
        ],
        "对角线移动": [
            (10, 10), (-10, -10), (15, -15), (-15, 15),
            (25, 25), (-25, -25), (30, -30), (-30, 30)
        ]
    }
    
    all_results = []
    direction_stats = {}
    
    for direction_name, moves in test_cases.items():
        print(f"\n📍 测试 {direction_name}")
        print("-" * 40)
        
        direction_results = []
        
        for i, (dx, dy) in enumerate(moves):
            print(f"[{i+1}/{len(moves)}] 测试移动: ({dx:4d}, {dy:4d})", end=" ")
            
            # 执行移动
            result = directional_mouse.move_mouse(dx, dy)
            
            if result["success"]:
                status = "✅ 成功"
                color = "🟢"
            else:
                status = "❌ 失败"
                color = "🔴"
            
            print(f"{status}")
            print(f"    实际: ({result['actual'][0]:4d}, {result['actual'][1]:4d})")
            print(f"    误差: ({result['error'][0]:4.1f}, {result['error'][1]:4.1f}) = {result['total_error']:5.2f}px")
            print(f"    因子: ({result['factors'][0]:.3f}, {result['factors'][1]:.3f})")
            print(f"    耗时: {result['duration']:.3f}s")
            
            direction_results.append(result)
            all_results.append(result)
            
            # 延迟确保鼠标位置稳定
            time.sleep(0.5)
        
        # 计算该方向的统计
        successful = [r for r in direction_results if r["success"]]
        total_count = len(direction_results)
        success_count = len(successful)
        success_rate = (success_count / total_count) * 100 if total_count > 0 else 0
        
        if direction_results:
            avg_error = sum(r["total_error"] for r in direction_results) / len(direction_results)
            max_error = max(r["total_error"] for r in direction_results)
            min_error = min(r["total_error"] for r in direction_results)
        else:
            avg_error = max_error = min_error = 0
        
        direction_stats[direction_name] = {
            "total": total_count,
            "success": success_count,
            "success_rate": success_rate,
            "avg_error": avg_error,
            "max_error": max_error,
            "min_error": min_error
        }
        
        print(f"\n📊 {direction_name} 统计:")
        print(f"    成功率: {success_rate:.1f}% ({success_count}/{total_count})")
        print(f"    平均误差: {avg_error:.2f}px")
        print(f"    误差范围: {min_error:.2f}px - {max_error:.2f}px")
    
    # 总体统计
    print("\n" + "="*60)
    print("📊 总体测试结果")
    print("="*60)
    
    total_tests = len(all_results)
    successful_tests = len([r for r in all_results if r["success"]])
    overall_success_rate = (successful_tests / total_tests) * 100 if total_tests > 0 else 0
    
    if all_results:
        overall_avg_error = sum(r["total_error"] for r in all_results) / len(all_results)
        overall_max_error = max(r["total_error"] for r in all_results)
        overall_min_error = min(r["total_error"] for r in all_results)
        
        # 计算误差分布
        precise_moves = len([r for r in all_results if r["total_error"] <= 2.0])
        accurate_moves = len([r for r in all_results if r["total_error"] <= 5.0])
    else:
        overall_avg_error = overall_max_error = overall_min_error = 0
        precise_moves = accurate_moves = 0
    
    print(f"总测试次数: {total_tests}")
    print(f"成功次数: {successful_tests}")
    print(f"总体成功率: {overall_success_rate:.1f}%")
    print(f"精确移动 (≤2px): {precise_moves} ({(precise_moves/total_tests)*100:.1f}%)")
    print(f"准确移动 (≤5px): {accurate_moves} ({(accurate_moves/total_tests)*100:.1f}%)")
    print(f"平均误差: {overall_avg_error:.2f}px")
    print(f"误差范围: {overall_min_error:.2f}px - {overall_max_error:.2f}px")
    
    # 各方向详细统计
    print(f"\n📈 各方向详细统计:")
    print("-" * 60)
    for direction, stats in direction_stats.items():
        print(f"{direction:15s}: {stats['success_rate']:5.1f}% | 平均误差: {stats['avg_error']:5.2f}px")
    
    # 系统性能报告
    print("\n")
    directional_mouse.print_performance_report()
    
    return {
        "overall_success_rate": overall_success_rate,
        "overall_avg_error": overall_avg_error,
        "direction_stats": direction_stats,
        "all_results": all_results
    }

def test_calibration_suggestion():
    """测试校准建议功能"""
    print("\n🔧 测试校准建议功能")
    print("="*40)
    
    directions = ["x_positive", "x_negative", "y_positive", "y_negative"]
    
    for direction in directions:
        print(f"\n校准 {direction}:")
        directional_mouse.calibrate_direction(direction, test_distance=30, test_count=3)

if __name__ == "__main__":
    print("🚀 启动方向性矫正系统测试")
    print("请确保鼠标位于屏幕中央区域，避免移动到屏幕边缘")
    
    # 等待用户准备
    input("按回车键开始测试...")
    
    # 执行精度测试
    results = test_directional_precision()
    
    # 如果成功率较低，提供校准建议
    if results["overall_success_rate"] < 70:
        print(f"\n⚠️ 当前成功率 {results['overall_success_rate']:.1f}% 较低")
        response = input("是否进行校准测试? (y/n): ").lower().strip()
        if response == 'y':
            test_calibration_suggestion()
    
    print("\n✅ 测试完成！")