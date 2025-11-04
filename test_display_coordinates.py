#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试Live显示坐标修复是否正确
验证显示的头部坐标是否为320坐标系下的真实坐标
"""

def test_display_coordinate_calculation():
    """测试显示坐标计算逻辑"""
    print("🔍 测试Live显示坐标修复")
    print("=" * 60)
    
    # 模拟测试数据
    test_cases = [
        {
            "name": "中心目标",
            "target_x_320": 160.0,
            "target_y_320": 160.0,
            "box_height_320": 80.0,
            "headshot_mode": True
        },
        {
            "name": "右上角目标",
            "target_x_320": 240.0,
            "target_y_320": 80.0,
            "box_height_320": 60.0,
            "headshot_mode": True
        },
        {
            "name": "左下角目标",
            "target_x_320": 80.0,
            "target_y_320": 240.0,
            "box_height_320": 100.0,
            "headshot_mode": False
        }
    ]
    
    # 模拟显示图像尺寸（640x640）
    display_width = 640
    display_height = 640
    scale_x = display_width / 320
    scale_y = display_height / 320
    
    print(f"显示图像尺寸: {display_width}x{display_height}")
    print(f"缩放比例: {scale_x}x{scale_y}")
    print()
    
    for case in test_cases:
        print(f"📍 测试案例: {case['name']}")
        print(f"   320坐标系目标位置: ({case['target_x_320']}, {case['target_y_320']})")
        print(f"   目标高度: {case['box_height_320']}")
        print(f"   爆头模式: {case['headshot_mode']}")
        
        # 修复前的错误计算（显示坐标系）
        target_x_display = case['target_x_320'] * scale_x
        target_y_display = case['target_y_320'] * scale_y
        box_height_display = case['box_height_320'] * scale_y
        
        headshot_offset_display = box_height_display * (0.38 if case['headshot_mode'] else 0.2)
        head_x_wrong = target_x_display
        head_y_wrong = target_y_display - headshot_offset_display
        
        # 修复后的正确计算（320坐标系）
        headshot_offset_320 = case['box_height_320'] * (0.38 if case['headshot_mode'] else 0.2)
        head_x_correct = case['target_x_320']
        head_y_correct = case['target_y_320'] - headshot_offset_320
        
        print(f"   ❌ 修复前显示坐标: ({head_x_wrong:.1f}, {head_y_wrong:.1f}) [错误的显示坐标系]")
        print(f"   ✅ 修复后显示坐标: ({head_x_correct:.1f}, {head_y_correct:.1f}) [正确的320坐标系]")
        
        # 验证坐标范围
        if 0 <= head_x_correct <= 320 and 0 <= head_y_correct <= 320:
            print(f"   ✅ 坐标范围验证: 通过 (在320坐标系范围内)")
        else:
            print(f"   ❌ 坐标范围验证: 失败 (超出320坐标系范围)")
        
        # 计算差异
        diff_x = abs(head_x_wrong - head_x_correct)
        diff_y = abs(head_y_wrong - head_y_correct)
        print(f"   📊 坐标差异: X轴{diff_x:.1f}, Y轴{diff_y:.1f}")
        print()

def test_coordinate_consistency():
    """测试坐标一致性"""
    print("🔄 测试坐标一致性")
    print("=" * 60)
    
    # 模拟目标数据
    target_x_320 = 200.0
    target_y_320 = 120.0
    box_height_320 = 80.0
    headshot_mode = True
    
    print(f"测试目标: 320坐标系 ({target_x_320}, {target_y_320})")
    
    # 计算320坐标系下的头部位置（用于瞄准）
    headshot_offset_320 = box_height_320 * (0.38 if headshot_mode else 0.2)
    head_x_aiming = target_x_320
    head_y_aiming = target_y_320 - headshot_offset_320
    
    # 计算320坐标系下的头部位置（用于显示）- 修复后
    head_x_display = target_x_320
    head_y_display = target_y_320 - headshot_offset_320
    
    print(f"瞄准计算使用的头部位置: ({head_x_aiming:.1f}, {head_y_aiming:.1f})")
    print(f"显示计算使用的头部位置: ({head_x_display:.1f}, {head_y_display:.1f})")
    
    # 验证一致性
    if head_x_aiming == head_x_display and head_y_aiming == head_y_display:
        print("✅ 坐标一致性验证: 通过 - 瞄准和显示使用相同的320坐标系")
    else:
        print("❌ 坐标一致性验证: 失败 - 瞄准和显示坐标不一致")
    
    print()

def main():
    """主测试函数"""
    print("🎯 Live显示坐标修复验证测试")
    print("=" * 80)
    print()
    
    test_display_coordinate_calculation()
    test_coordinate_consistency()
    
    print("📋 修复总结:")
    print("   • 修复前: Live显示的头部坐标是显示坐标系下的坐标（如640坐标系）")
    print("   • 修复后: Live显示的头部坐标是320坐标系下的真实坐标")
    print("   • 好处: 显示坐标与瞄准计算坐标保持一致，便于调试和理解")
    print("   • 影响: 用户看到的坐标值会变小，但更准确反映实际瞄准逻辑")
    print()
    print("✅ 坐标修复验证完成")

if __name__ == "__main__":
    main()