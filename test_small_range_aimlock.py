#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
小范围锁头功能模拟测试
基于8-12px最佳距离的高精度锁头算法
"""

import time
import math
import random
from directional_correction import DirectionalCorrection

class SmallRangeAimLock:
    """小范围锁头系统"""
    
    def __init__(self):
        self.correction = DirectionalCorrection()
        self.optimal_segment_size = 10  # 基于测试结果的最佳分段大小
        self.max_single_move = 12      # 单次移动最大距离
        self.min_segment_size = 8      # 最小分段大小
        self.precision_threshold = 3   # 精度阈值(px)
        
    def calculate_distance(self, dx, dy):
        """计算两点间距离"""
        return math.sqrt(dx*dx + dy*dy)
    
    def calculate_segments(self, dx, dy):
        """计算分段移动路径"""
        total_distance = self.calculate_distance(dx, dy)
        
        if total_distance <= self.max_single_move:
            # 小距离直接移动
            return [(dx, dy)]
        
        # 计算分段数量
        segments = max(2, int(total_distance / self.optimal_segment_size))
        
        # 计算每段的移动量
        segment_dx = dx / segments
        segment_dy = dy / segments
        
        # 生成分段路径
        path = []
        for i in range(segments):
            path.append((
                round(segment_dx),
                round(segment_dy)
            ))
        
        return path
    
    def smooth_aimlock(self, target_dx, target_dy, simulate=True):
        """
        平滑锁头移动
        
        Args:
            target_dx: 目标X偏移
            target_dy: 目标Y偏移
            simulate: 是否为模拟模式
        
        Returns:
            dict: 移动结果统计
        """
        print(f"🎯 开始锁头移动: 目标偏移({target_dx}, {target_dy})")
        
        total_distance = self.calculate_distance(target_dx, target_dy)
        print(f"📏 总距离: {total_distance:.2f}px")
        
        # 计算移动路径
        segments = self.calculate_segments(target_dx, target_dy)
        print(f"🛤️  分段路径: {len(segments)}段")
        
        results = {
            'total_segments': len(segments),
            'successful_moves': 0,
            'total_error': 0,
            'total_time': 0,
            'segment_results': []
        }
        
        cumulative_error = 0
        start_time = time.time()
        
        for i, (dx, dy) in enumerate(segments):
            segment_distance = self.calculate_distance(dx, dy)
            print(f"  📍 第{i+1}段: ({dx:+3}, {dy:+3}) 距离: {segment_distance:.1f}px")
            
            if simulate:
                # 模拟移动结果
                move_start = time.time()
                
                # 基于测试数据模拟误差
                if segment_distance <= 12:
                    # 8-12px范围，高精度
                    simulated_error = random.uniform(0.5, 2.5)
                    success = True
                elif segment_distance <= 15:
                    # 12-15px范围，良好精度
                    simulated_error = random.uniform(2.0, 4.0)
                    success = random.random() > 0.125  # 87.5%成功率
                else:
                    # >15px，精度下降
                    simulated_error = random.uniform(3.0, 8.0)
                    success = random.random() > 0.3
                
                move_time = 0.25  # 基于测试的稳定移动时间
                time.sleep(0.1)   # 模拟移动延迟
                
            else:
                # 实际移动
                move_start = time.time()
                result = self.correction.move_mouse(dx, dy)
                move_time = time.time() - move_start
                
                simulated_error = result.get('error', 0)
                success = result.get('success', False)
            
            # 记录结果
            segment_result = {
                'segment': i + 1,
                'target': (dx, dy),
                'distance': segment_distance,
                'error': simulated_error,
                'success': success,
                'time': move_time
            }
            
            results['segment_results'].append(segment_result)
            results['total_error'] += simulated_error
            results['total_time'] += move_time
            
            if success:
                results['successful_moves'] += 1
                print(f"    ✅ 成功 - 误差: {simulated_error:.2f}px, 用时: {move_time:.3f}s")
            else:
                print(f"    ❌ 失败 - 误差: {simulated_error:.2f}px, 用时: {move_time:.3f}s")
            
            cumulative_error += simulated_error
            
            # 小延迟确保稳定性
            time.sleep(0.05)
        
        # 计算总体统计
        results['success_rate'] = (results['successful_moves'] / results['total_segments']) * 100
        results['average_error'] = results['total_error'] / results['total_segments']
        results['total_distance'] = total_distance
        results['final_error'] = cumulative_error
        
        print(f"\n📊 锁头移动完成:")
        print(f"   总段数: {results['total_segments']}")
        print(f"   成功段数: {results['successful_moves']}")
        print(f"   成功率: {results['success_rate']:.1f}%")
        print(f"   平均误差: {results['average_error']:.2f}px")
        print(f"   总用时: {results['total_time']:.3f}s")
        print(f"   累积误差: {results['final_error']:.2f}px")
        
        return results

def test_aimlock_scenarios():
    """测试不同锁头场景"""
    aimlock = SmallRangeAimLock()
    
    # 测试场景
    test_cases = [
        # 小范围锁头 (≤15px)
        {"name": "近距离目标", "dx": 8, "dy": 6},
        {"name": "中近距离目标", "dx": 12, "dy": 9},
        {"name": "边界距离目标", "dx": 15, "dy": 10},
        
        # 中等范围锁头 (15-30px)
        {"name": "中距离目标", "dx": 20, "dy": 15},
        {"name": "中距离斜向目标", "dx": 25, "dy": 18},
        
        # 较大范围锁头 (30-50px)
        {"name": "远距离目标", "dx": 35, "dy": 25},
        {"name": "远距离水平目标", "dx": 45, "dy": 8},
        
        # 极端情况
        {"name": "极小目标", "dx": 3, "dy": 2},
        {"name": "单轴移动", "dx": 30, "dy": 0},
        {"name": "大角度目标", "dx": 40, "dy": 40},
    ]
    
    print("🎮 小范围锁头功能测试")
    print("=" * 50)
    print("基于8-12px最佳距离的分段锁头算法")
    print("使用0.68矫正因子进行高精度移动")
    print("=" * 50)
    
    all_results = []
    
    for i, case in enumerate(test_cases, 1):
        print(f"\n🎯 测试 {i}: {case['name']}")
        print("-" * 30)
        
        result = aimlock.smooth_aimlock(
            case['dx'], 
            case['dy'], 
            simulate=True
        )
        
        result['test_name'] = case['name']
        all_results.append(result)
        
        # 短暂延迟
        time.sleep(0.5)
    
    # 总体分析
    print("\n" + "=" * 50)
    print("📈 总体测试结果分析")
    print("=" * 50)
    
    total_tests = len(all_results)
    total_segments = sum(r['total_segments'] for r in all_results)
    total_successful = sum(r['successful_moves'] for r in all_results)
    overall_success_rate = (total_successful / total_segments) * 100
    
    print(f"总测试场景: {total_tests}")
    print(f"总移动段数: {total_segments}")
    print(f"成功段数: {total_successful}")
    print(f"整体成功率: {overall_success_rate:.1f}%")
    
    # 按距离分类分析
    small_range = [r for r in all_results if r['total_distance'] <= 15]
    medium_range = [r for r in all_results if 15 < r['total_distance'] <= 30]
    large_range = [r for r in all_results if r['total_distance'] > 30]
    
    print(f"\n📊 按距离分类:")
    if small_range:
        avg_success = sum(r['success_rate'] for r in small_range) / len(small_range)
        print(f"   小范围(≤15px): {len(small_range)}个, 平均成功率: {avg_success:.1f}%")
    
    if medium_range:
        avg_success = sum(r['success_rate'] for r in medium_range) / len(medium_range)
        print(f"   中等范围(15-30px): {len(medium_range)}个, 平均成功率: {avg_success:.1f}%")
    
    if large_range:
        avg_success = sum(r['success_rate'] for r in large_range) / len(large_range)
        print(f"   大范围(>30px): {len(large_range)}个, 平均成功率: {avg_success:.1f}%")
    
    # 最佳和最差表现
    best_result = max(all_results, key=lambda x: x['success_rate'])
    worst_result = min(all_results, key=lambda x: x['success_rate'])
    
    print(f"\n🏆 最佳表现: {best_result['test_name']} - {best_result['success_rate']:.1f}%")
    print(f"⚠️  最差表现: {worst_result['test_name']} - {worst_result['success_rate']:.1f}%")
    
    return all_results

if __name__ == "__main__":
    print("🎯 小范围锁头功能模拟测试")
    print("请确保鼠标位于屏幕中央区域")
    print("测试将在3秒后开始...")
    
    for i in range(3, 0, -1):
        print(f"倒计时: {i}")
        time.sleep(1)
    
    try:
        results = test_aimlock_scenarios()
        print("\n✅ 测试完成!")
        
    except KeyboardInterrupt:
        print("\n⚠️ 测试被用户中断")
    except Exception as e:
        print(f"\n❌ 测试出错: {e}")