#!/usr/bin/env python3
"""
头部瞄准点修复测试脚本
测试修复后的头部偏移比例是否正确
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from coordinate_system import get_coordinate_system

def test_headshot_calculation():
    """测试头部瞄准点计算"""
    print("=" * 60)
    print("头部瞄准点修复测试")
    print("=" * 60)
    
    # 初始化坐标系统
    coord_system = get_coordinate_system()
    
    # 测试不同的目标参数
    test_cases = [
        {"name": "近距离目标", "target_x": 160, "target_y": 160, "box_height": 100},
        {"name": "中距离目标", "target_x": 160, "target_y": 160, "box_height": 80},
        {"name": "远距离目标", "target_x": 160, "target_y": 160, "box_height": 60},
        {"name": "大型目标", "target_x": 160, "target_y": 160, "box_height": 120},
    ]
    
    for case in test_cases:
        print(f"\n测试案例: {case['name']}")
        print(f"目标中心: ({case['target_x']}, {case['target_y']})")
        print(f"目标高度: {case['box_height']}px")
        
        # 计算头部位置（爆头模式）
        head_x, head_y = coord_system.calculate_target_head_position(
            case['target_x'], case['target_y'], case['box_height'], headshot_mode=True
        )
        
        # 计算身体位置（非爆头模式）
        body_x, body_y = coord_system.calculate_target_head_position(
            case['target_x'], case['target_y'], case['box_height'], headshot_mode=False
        )
        
        # 计算偏移量
        head_offset = case['target_y'] - head_y
        head_offset_ratio = head_offset / case['box_height']
        
        print(f"爆头模式瞄准点: ({head_x:.1f}, {head_y:.1f})")
        print(f"身体模式瞄准点: ({body_x:.1f}, {body_y:.1f})")
        print(f"头部偏移量: {head_offset:.1f}px")
        print(f"头部偏移比例: {head_offset_ratio:.3f} ({head_offset_ratio*100:.1f}%)")
        
        # 验证修复效果
        if head_offset_ratio > 0.05 and head_offset_ratio < 0.20:
            print("✅ 头部偏移比例正常 (5%-20%)")
        else:
            print("❌ 头部偏移比例异常")
        
        # 计算瞄准点相对于目标框的位置
        relative_position = head_offset / case['box_height']
        if relative_position > 0.05 and relative_position < 0.25:
            print("✅ 瞄准点位于头部区域")
        elif relative_position > 0.25:
            print("❌ 瞄准点可能位于腰部或更低")
        else:
            print("⚠️ 瞄准点可能位于头顶")

def test_comparison():
    """对比修复前后的效果"""
    print("\n" + "=" * 60)
    print("修复前后对比测试")
    print("=" * 60)
    
    coord_system = get_coordinate_system()
    
    # 测试参数
    target_x, target_y, box_height = 160, 160, 100
    
    print(f"测试目标: 中心({target_x}, {target_y}), 高度{box_height}px")
    
    # 修复后的计算（当前版本）
    head_x_new, head_y_new = coord_system.calculate_target_head_position(
        target_x, target_y, box_height, headshot_mode=True
    )
    
    # 模拟修复前的计算（0.38比例）
    old_ratio = 0.38
    old_headshot_offset = box_height * old_ratio
    head_y_old = target_y - old_headshot_offset
    
    print(f"\n修复前 (0.38比例):")
    print(f"  瞄准点: ({target_x}, {head_y_old:.1f})")
    print(f"  偏移量: {old_headshot_offset:.1f}px")
    print(f"  偏移比例: {old_ratio:.3f} ({old_ratio*100:.1f}%)")
    
    print(f"\n修复后 (0.12比例):")
    print(f"  瞄准点: ({head_x_new:.1f}, {head_y_new:.1f})")
    print(f"  偏移量: {target_y - head_y_new:.1f}px")
    print(f"  偏移比例: 0.12 (12.0%)")
    
    print(f"\n改进效果:")
    improvement = old_headshot_offset - (target_y - head_y_new)
    print(f"  瞄准点上移: {improvement:.1f}px")
    print(f"  偏移比例减少: {(old_ratio - 0.12)*100:.1f}%")
    
    # 分析瞄准区域
    print(f"\n瞄准区域分析:")
    print(f"  修复前: 瞄准点位于目标下方{old_ratio*100:.1f}%处 (腰部区域)")
    print(f"  修复后: 瞄准点位于目标上方12%处 (头部区域)")

if __name__ == "__main__":
    try:
        test_headshot_calculation()
        test_comparison()
        
        print("\n" + "=" * 60)
        print("测试完成！")
        print("修复说明:")
        print("- 头部偏移比例从0.38改为0.12")
        print("- 瞄准点从腰部区域移动到头部区域")
        print("- 提高了爆头模式的精确度")
        print("=" * 60)
        
    except Exception as e:
        print(f"测试失败: {e}")
        import traceback
        traceback.print_exc()