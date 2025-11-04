#!/usr/bin/env python3
"""
鼠标移动速度测试脚本
测试优化后的移动速度性能
"""

import time
import sys
import os

# 添加项目根目录到路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from non_blocking_smooth_movement import NonBlockingSmoothMovement

def mock_move_function(x: float, y: float) -> bool:
    """模拟鼠标移动函数"""
    print(f"  移动: ({x:+6.1f}, {y:+6.1f})")
    return True

def test_movement_speed():
    """测试移动速度"""
    print("🚀 鼠标移动速度测试")
    print("=" * 50)
    
    # 创建平滑移动系统
    smooth_mover = NonBlockingSmoothMovement(mock_move_function)
    
    # 测试用例
    test_cases = [
        (100, 0, "100像素水平移动"),
        (0, 100, "100像素垂直移动"),
        (150, 0, "150像素水平移动"),
        (106, 106, "150像素对角线移动"),
        (200, 0, "200像素水平移动"),
        (300, 0, "300像素水平移动"),
    ]
    
    for dx, dy, description in test_cases:
        print(f"\n📏 {description}")
        print(f"   目标距离: {(dx*dx + dy*dy)**0.5:.1f}像素")
        
        # 计算移动步骤
        steps = smooth_mover.calculate_movement_steps(dx, dy)
        print(f"   移动步数: {len(steps)}步")
        
        # 测量移动时间
        start_time = time.time()
        
        for i, (step_x, step_y) in enumerate(steps):
            # 模拟实际移动
            mock_move_function(step_x, step_y)
            
            # 计算延迟
            if i < len(steps) - 1:
                step_distance = (step_x*step_x + step_y*step_y)**0.5
                delay = smooth_mover.get_step_delay(i, len(steps), step_distance)
                if delay > 0:
                    time.sleep(delay)
        
        end_time = time.time()
        total_time = (end_time - start_time) * 1000  # 转换为毫秒
        
        print(f"   移动时间: {total_time:.1f}ms")
        print(f"   平均速度: {(dx*dx + dy*dy)**0.5 / (total_time/1000):.0f}像素/秒")
        
        # 分析步骤
        print("   步骤分析:")
        for i, (step_x, step_y) in enumerate(steps):
            step_distance = (step_x*step_x + step_y*step_y)**0.5
            delay = smooth_mover.get_step_delay(i, len(steps), step_distance)
            print(f"     步骤{i+1}: 距离{step_distance:.1f}px, 延迟{delay*1000:.1f}ms")
    
    # 停止移动系统
    smooth_mover.stop()
    
    print("\n✅ 速度测试完成")
    print("\n🎯 优化效果:")
    print("   - 基础延迟: 0ms (完全移除)")
    print("   - 最小步长: 50像素 (减少细分)")
    print("   - 检测间隔: 0.5ms (提升响应)")
    print("   - 延迟变化: 0ms (完全移除)")

if __name__ == "__main__":
    test_movement_speed()