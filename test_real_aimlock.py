#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
实际鼠标移动的小范围锁头测试
基于8-12px最佳距离的高精度锁头算法
"""

import time
import math
from directional_correction import DirectionalCorrection

class RealAimLock:
    """实际鼠标移动的小范围锁头系统"""
    
    def __init__(self):
        self.correction = DirectionalCorrection()
        self.optimal_segment_size = 10  # 基于测试结果的最佳分段大小
        self.max_single_move = 12      # 单次移动最大距离
        self.min_segment_size = 8      # 最小分段大小
        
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
    
    def real_aimlock(self, target_dx, target_dy):
        """
        实际鼠标锁头移动
        
        Args:
            target_dx: 目标X偏移
            target_dy: 目标Y偏移
        
        Returns:
            dict: 移动结果统计
        """
        print(f"🎯 开始实际锁头移动: 目标偏移({target_dx}, {target_dy})")
        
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
            
            # 实际移动鼠标
            move_start = time.time()
            result = self.correction.move_mouse(dx, dy)
            move_time = time.time() - move_start
            
            # 正确处理error字段 - 可能是元组或数字
            error_raw = result.get('error', (0, 0))
            total_error = result.get('total_error', 0)
            success = result.get('success', False)
            
            # 如果error是元组，计算总误差
            if isinstance(error_raw, tuple):
                error_x, error_y = error_raw
                calculated_error = (error_x**2 + error_y**2)**0.5
            else:
                calculated_error = float(error_raw)
            
            # 使用total_error字段，如果没有则使用计算的误差
            final_error = total_error if total_error > 0 else calculated_error
            
            # 记录结果
            segment_result = {
                'segment': i + 1,
                'target': (dx, dy),
                'distance': segment_distance,
                'error': final_error,
                'error_detail': error_raw,
                'success': success,
                'time': move_time
            }
            
            results['segment_results'].append(segment_result)
            results['total_error'] += final_error
            results['total_time'] += move_time
            
            if success:
                results['successful_moves'] += 1
                print(f"    ✅ 成功 - 误差: {final_error:.2f}px, 用时: {move_time:.3f}s")
            else:
                print(f"    ❌ 失败 - 误差: {final_error:.2f}px, 用时: {move_time:.3f}s")
            
            cumulative_error += final_error
            
            # 段间延迟确保稳定性
            time.sleep(0.2)
        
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

def test_real_aimlock():
    """测试实际鼠标锁头移动"""
    aimlock = RealAimLock()
    
    # 简化的测试场景 - 从小到大
    test_cases = [
        {"name": "极小移动", "dx": 5, "dy": 3},
        {"name": "小范围移动", "dx": 10, "dy": 8},
        {"name": "中等移动", "dx": 20, "dy": 15},
        {"name": "较大移动", "dx": 30, "dy": 20},
    ]
    
    print("🎮 实际鼠标锁头功能测试")
    print("=" * 50)
    print("⚠️  警告: 这将实际移动您的鼠标!")
    print("请确保鼠标位于屏幕中央安全区域")
    print("按 Ctrl+C 可随时中断测试")
    print("=" * 50)
    
    # 额外确认
    input("按 Enter 键确认开始实际鼠标移动测试...")
    
    all_results = []
    
    for i, case in enumerate(test_cases, 1):
        print(f"\n🎯 测试 {i}: {case['name']}")
        print("-" * 30)
        print("测试将在3秒后开始...")
        
        # 每个测试前的倒计时
        for j in range(3, 0, -1):
            print(f"倒计时: {j}")
            time.sleep(1)
        
        result = aimlock.real_aimlock(case['dx'], case['dy'])
        result['test_name'] = case['name']
        all_results.append(result)
        
        # 测试间隔
        print("\n等待5秒后进行下一个测试...")
        time.sleep(5)
    
    # 总体分析
    print("\n" + "=" * 50)
    print("📈 实际测试结果分析")
    print("=" * 50)
    
    total_tests = len(all_results)
    total_segments = sum(r['total_segments'] for r in all_results)
    total_successful = sum(r['successful_moves'] for r in all_results)
    overall_success_rate = (total_successful / total_segments) * 100 if total_segments > 0 else 0
    
    print(f"总测试场景: {total_tests}")
    print(f"总移动段数: {total_segments}")
    print(f"成功段数: {total_successful}")
    print(f"整体成功率: {overall_success_rate:.1f}%")
    
    # 详细结果
    print(f"\n📊 各测试详情:")
    for result in all_results:
        print(f"   {result['test_name']}: {result['success_rate']:.1f}% 成功率, "
              f"平均误差 {result['average_error']:.2f}px")
    
    return all_results

if __name__ == "__main__":
    try:
        results = test_real_aimlock()
        print("\n✅ 实际测试完成!")
        
    except KeyboardInterrupt:
        print("\n⚠️ 测试被用户中断")
    except Exception as e:
        print(f"\n❌ 测试出错: {e}")
        import traceback
        traceback.print_exc()