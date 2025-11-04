#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
小范围移动精度测试脚本
专门测试5px, 10px, 15px等小距离移动的精度
使用统一的0.68矫正因子
"""

import time
import pyautogui
from directional_correction import DirectionalCorrection

def test_small_movements():
    """测试小范围移动的精度"""
    print("🎯 开始小范围移动精度测试 (矫正因子: 0.68)")
    print("=" * 50)
    
    # 初始化方向性矫正系统
    directional_mouse = DirectionalCorrection()
    
    # 小范围测试移动距离
    test_distances = [3, 5, 8, 10, 12, 15]
    
    # 测试方向
    test_directions = [
        (1, 0, "右"),
        (-1, 0, "左"), 
        (0, 1, "下"),
        (0, -1, "上"),
        (1, 1, "右下"),
        (-1, -1, "左上"),
        (1, -1, "右上"),
        (-1, 1, "左下")
    ]
    
    all_results = []
    
    print(f"📊 当前矫正因子: {directional_mouse.correction_factors}")
    print()
    
    for distance in test_distances:
        print(f"🔍 测试距离: {distance}px")
        print("-" * 30)
        
        distance_results = []
        
        for dx_unit, dy_unit, direction_name in test_directions:
            dx = dx_unit * distance
            dy = dy_unit * distance
            
            print(f"  测试方向: {direction_name} ({dx:+3d}, {dy:+3d})")
            
            # 执行移动测试
            result = directional_mouse.move_mouse(dx, dy, verify=True)
            distance_results.append(result)
            
            # 显示结果
            if result["success"]:
                print(f"    ✅ 成功 - 误差: {result['total_error']:.2f}px, 用时: {result['duration']:.3f}s")
            else:
                print(f"    ❌ 失败 - 误差: {result['total_error']:.2f}px, 用时: {result['duration']:.3f}s")
            
            # 短暂延迟
            time.sleep(0.3)
        
        # 计算该距离的统计信息
        successful_moves = [r for r in distance_results if r["success"]]
        success_rate = len(successful_moves) / len(distance_results) * 100
        avg_error = sum(r["total_error"] for r in distance_results) / len(distance_results)
        avg_duration = sum(r["duration"] for r in distance_results) / len(distance_results)
        
        print(f"  📈 {distance}px 统计: 成功率 {success_rate:.1f}%, 平均误差 {avg_error:.2f}px, 平均用时 {avg_duration:.3f}s")
        print()
        
        all_results.extend(distance_results)
    
    # 总体统计
    print("=" * 50)
    print("📊 总体测试结果")
    print("=" * 50)
    
    total_tests = len(all_results)
    successful_tests = len([r for r in all_results if r["success"]])
    overall_success_rate = successful_tests / total_tests * 100
    overall_avg_error = sum(r["total_error"] for r in all_results) / total_tests
    overall_avg_duration = sum(r["duration"] for r in all_results) / total_tests
    
    print(f"总测试次数: {total_tests}")
    print(f"成功次数: {successful_tests}")
    print(f"总体成功率: {overall_success_rate:.1f}%")
    print(f"平均误差: {overall_avg_error:.2f}px")
    print(f"平均用时: {overall_avg_duration:.3f}s")
    
    # 按距离分析
    print("\n📈 按距离分析:")
    for distance in test_distances:
        distance_results = [r for r in all_results 
                          if abs(abs(r["expected"][0]) - distance) < 0.1 or 
                             abs(abs(r["expected"][1]) - distance) < 0.1]
        if distance_results:
            success_rate = len([r for r in distance_results if r["success"]]) / len(distance_results) * 100
            avg_error = sum(r["total_error"] for r in distance_results) / len(distance_results)
            print(f"  {distance:2d}px: 成功率 {success_rate:5.1f}%, 平均误差 {avg_error:5.2f}px")
    
    # 精度分析
    print("\n🎯 精度分析:")
    precise_moves = len([r for r in all_results if r["total_error"] <= 2])
    good_moves = len([r for r in all_results if 2 < r["total_error"] <= 5])
    acceptable_moves = len([r for r in all_results if 5 < r["total_error"] <= 10])
    poor_moves = len([r for r in all_results if r["total_error"] > 10])
    
    print(f"  精确移动 (≤2px):   {precise_moves:3d} ({precise_moves/total_tests*100:5.1f}%)")
    print(f"  良好移动 (2-5px):   {good_moves:3d} ({good_moves/total_tests*100:5.1f}%)")
    print(f"  可接受移动 (5-10px): {acceptable_moves:3d} ({acceptable_moves/total_tests*100:5.1f}%)")
    print(f"  较差移动 (>10px):   {poor_moves:3d} ({poor_moves/total_tests*100:5.1f}%)")
    
    return all_results

if __name__ == "__main__":
    print("🚀 小范围移动精度测试")
    print("请确保鼠标位于屏幕中央区域")
    print("测试将在3秒后开始...")
    
    for i in range(3, 0, -1):
        print(f"倒计时: {i}")
        time.sleep(1)
    
    results = test_small_movements()
    
    print("\n✅ 测试完成!")