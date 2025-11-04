#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试截图区域修复效果
对比原始配置、改进配置和固定中心配置
"""

import win32api
from enhanced_detection_config import get_enhanced_detection_config
from fixed_center_capture_config import FixedCenterCaptureConfig

def test_all_capture_configs():
    """测试所有截图区域配置"""
    print("🧪 测试截图区域配置修复效果")
    print("=" * 80)
    
    # 获取屏幕信息
    screen_width = win32api.GetSystemMetrics(0)
    screen_height = win32api.GetSystemMetrics(1)
    screen_center_x = screen_width // 2
    screen_center_y = screen_height // 2
    
    print(f"📺 屏幕信息:")
    print(f"   • 分辨率: {screen_width}x{screen_height}")
    print(f"   • 屏幕中心: ({screen_center_x}, {screen_center_y})")
    
    # 测试1: 改进后的增强检测配置（屏幕中心）
    print(f"\n🔧 方案1: 改进后的增强检测配置")
    print("-" * 50)
    
    enhanced_config = get_enhanced_detection_config()
    left1, top1, right1, bottom1 = enhanced_config.get_screen_center_region()
    
    # 计算区域中心和偏差
    region_center_x1 = left1 + (right1 - left1) // 2
    region_center_y1 = top1 + (bottom1 - top1) // 2
    offset_x1 = region_center_x1 - screen_center_x
    offset_y1 = region_center_y1 - screen_center_y
    
    print(f"   • 截图区域: ({left1}, {top1}) 到 ({right1}, {bottom1})")
    print(f"   • 区域尺寸: {right1-left1}x{bottom1-top1}")
    print(f"   • 区域中心: ({region_center_x1}, {region_center_y1})")
    print(f"   • 与屏幕中心偏差: ({offset_x1}, {offset_y1}) 像素")
    
    if abs(offset_x1) <= 1 and abs(offset_y1) <= 1:
        print(f"   ✅ 完美居中")
    else:
        print(f"   ⚠️ 存在 {abs(offset_x1) + abs(offset_y1)} 像素偏差")
    
    # 测试2: 固定中心配置
    print(f"\n🎯 方案2: 固定屏幕中心配置")
    print("-" * 50)
    
    fixed_config = FixedCenterCaptureConfig()
    left2, top2, right2, bottom2 = fixed_config.get_fixed_center_region()
    
    # 计算区域中心和偏差
    region_center_x2 = left2 + (right2 - left2) // 2
    region_center_y2 = top2 + (bottom2 - top2) // 2
    offset_x2 = region_center_x2 - screen_center_x
    offset_y2 = region_center_y2 - screen_center_y
    
    print(f"   • 截图区域: ({left2}, {top2}) 到 ({right2}, {bottom2})")
    print(f"   • 区域尺寸: {right2-left2}x{bottom2-top2}")
    print(f"   • 区域中心: ({region_center_x2}, {region_center_y2})")
    print(f"   • 与屏幕中心偏差: ({offset_x2}, {offset_y2}) 像素")
    
    if abs(offset_x2) <= 1 and abs(offset_y2) <= 1:
        print(f"   ✅ 完美居中")
    else:
        print(f"   ⚠️ 存在 {abs(offset_x2) + abs(offset_y2)} 像素偏差")
    
    # 对比分析
    print(f"\n📊 配置对比分析")
    print("-" * 50)
    
    # 检查两个方案是否产生相同结果
    if (left1, top1, right1, bottom1) == (left2, top2, right2, bottom2):
        print("✅ 两种方案产生相同的截图区域")
    else:
        print("⚠️ 两种方案产生不同的截图区域")
        print(f"   方案1区域: ({left1}, {top1}, {right1}, {bottom1})")
        print(f"   方案2区域: ({left2}, {top2}, {right2}, {bottom2})")
        
        # 计算差异
        diff_left = abs(left1 - left2)
        diff_top = abs(top1 - top2)
        diff_right = abs(right1 - right2)
        diff_bottom = abs(bottom1 - bottom2)
        
        print(f"   差异: left={diff_left}, top={diff_top}, right={diff_right}, bottom={diff_bottom}")
    
    # 推荐方案
    print(f"\n💡 推荐方案")
    print("-" * 50)
    
    total_offset1 = abs(offset_x1) + abs(offset_y1)
    total_offset2 = abs(offset_x2) + abs(offset_y2)
    
    if total_offset1 <= total_offset2:
        print("🏆 推荐使用方案1：改进后的增强检测配置")
        print("   • 优点: 集成在现有系统中，无需额外配置")
        print("   • 适用: 大多数情况下都能正确居中")
    else:
        print("🏆 推荐使用方案2：固定屏幕中心配置")
        print("   • 优点: 保证绝对居中，逻辑简单明确")
        print("   • 适用: 需要精确居中的场景")
    
    # 实际应用建议
    print(f"\n🚀 实际应用建议")
    print("-" * 50)
    
    if screen_width == 2560 and screen_height == 1600:
        expected_left = screen_center_x - 320  # 1280 - 320 = 960
        expected_top = screen_center_y - 320   # 800 - 320 = 480
        expected_right = expected_left + 640   # 960 + 640 = 1600
        expected_bottom = expected_top + 640   # 480 + 640 = 1120
        
        print(f"对于你的2560x1600屏幕，理想的截图区域应该是:")
        print(f"   • 区域: ({expected_left}, {expected_top}) 到 ({expected_right}, {expected_bottom})")
        print(f"   • 这样准星就在截图区域的正中心 (320, 320)")
        
        # 检查当前配置是否符合预期
        if (left1, top1, right1, bottom1) == (expected_left, expected_top, expected_right, expected_bottom):
            print(f"   ✅ 当前配置完全符合预期！")
        else:
            print(f"   ⚠️ 当前配置与预期不符")
            print(f"   当前: ({left1}, {top1}) 到 ({right1}, {bottom1})")
            print(f"   预期: ({expected_left}, {expected_top}) 到 ({expected_right}, {expected_bottom})")
    
    return {
        'enhanced_config': (left1, top1, right1, bottom1),
        'fixed_config': (left2, top2, right2, bottom2),
        'enhanced_offset': (offset_x1, offset_y1),
        'fixed_offset': (offset_x2, offset_y2)
    }

def simulate_original_issue():
    """模拟原始问题"""
    print(f"\n🔍 模拟原始问题分析")
    print("-" * 50)
    
    # 你提到的原始截图区域
    original_left, original_top = 1378, 643
    original_right, original_bottom = 2018, 1283
    
    screen_width = 2560
    screen_height = 1600
    screen_center_x = screen_width // 2  # 1280
    screen_center_y = screen_height // 2  # 800
    
    # 计算原始区域的中心
    original_center_x = original_left + (original_right - original_left) // 2
    original_center_y = original_top + (original_bottom - original_top) // 2
    
    # 计算偏差
    original_offset_x = original_center_x - screen_center_x
    original_offset_y = original_center_y - screen_center_y
    
    print(f"原始问题截图区域: ({original_left}, {original_top}) 到 ({original_right}, {original_bottom})")
    print(f"原始区域中心: ({original_center_x}, {original_center_y})")
    print(f"屏幕中心: ({screen_center_x}, {screen_center_y})")
    print(f"原始偏差: ({original_offset_x}, {original_offset_y}) 像素")
    print(f"总偏差: {abs(original_offset_x) + abs(original_offset_y)} 像素")
    
    print(f"\n❌ 原始问题:")
    print(f"   • 截图区域不在屏幕正中心")
    print(f"   • 准星位置计算可能不准确")
    print(f"   • 瞄准可能存在系统性偏差")

if __name__ == "__main__":
    # 运行所有测试
    results = test_all_capture_configs()
    simulate_original_issue()
    
    print(f"\n" + "=" * 80)
    print("🏁 测试完成")
    
    # 输出最终建议
    enhanced_offset = abs(results['enhanced_offset'][0]) + abs(results['enhanced_offset'][1])
    fixed_offset = abs(results['fixed_offset'][0]) + abs(results['fixed_offset'][1])
    
    if enhanced_offset == 0 and fixed_offset == 0:
        print("🎉 两种方案都能完美居中！建议使用方案1（改进的增强检测配置）")
    elif enhanced_offset <= 2:
        print("✅ 改进的增强检测配置已经足够精确，建议使用方案1")
    else:
        print("🎯 建议使用方案2（固定屏幕中心配置）以获得最佳精度")
    
    print("\n💡 下一步:")
    print("   1. 选择合适的配置方案")
    print("   2. 更新 main_onnx.py 使用新的配置")
    print("   3. 测试瞄准精度是否改善")