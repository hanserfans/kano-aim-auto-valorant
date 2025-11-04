#!/usr/bin/env python3
"""
测试准星位置修复
验证坐标系统是否正确使用传入的准星位置而不是硬编码的检测中心
"""

from coordinate_system import get_coordinate_system
from dynamic_tracking_system import get_aiming_system

def test_crosshair_position_fix():
    """测试准星位置修复"""
    print("🧪 测试准星位置修复")
    print("=" * 50)
    
    # 初始化坐标系统
    coord_system = get_coordinate_system(
        detection_size=320,
        game_width=2560,
        game_height=1600,
        game_fov=103.0
    )
    
    # 测试用例
    test_cases = [
        {
            "name": "默认准星位置（检测中心）",
            "target_x": 100.0,
            "target_y": 100.0,
            "crosshair_x": None,  # 应该使用默认值160.0
            "crosshair_y": None   # 应该使用默认值160.0
        },
        {
            "name": "自定义准星位置",
            "target_x": 100.0,
            "target_y": 100.0,
            "crosshair_x": 200.0,  # 自定义准星位置
            "crosshair_y": 150.0   # 自定义准星位置
        },
        {
            "name": "屏幕捕获区域中心",
            "target_x": 25.3,
            "target_y": 104.0,
            "crosshair_x": 1280.0,  # 屏幕捕获区域中心
            "crosshair_y": 800.0    # 屏幕捕获区域中心
        }
    ]
    
    for i, case in enumerate(test_cases, 1):
        print(f"\n📋 测试用例 {i}: {case['name']}")
        print(f"   目标位置: ({case['target_x']}, {case['target_y']})")
        print(f"   准星位置: ({case['crosshair_x']}, {case['crosshair_y']})")
        
        # 计算偏移信息
        offset_info = coord_system.calculate_crosshair_to_target_offset(
            case['target_x'], 
            case['target_y'],
            case['crosshair_x'],
            case['crosshair_y']
        )
        
        # 显示结果
        crosshair_used = offset_info['crosshair']
        print(f"   实际使用的准星位置: ({crosshair_used['x']}, {crosshair_used['y']})")
        print(f"   像素偏移: ({offset_info['pixel']['x']:.1f}, {offset_info['pixel']['y']:.1f})")
        print(f"   角度偏移: ({offset_info['angle']['h']:.3f}°, {offset_info['angle']['v']:.3f}°)")
        print(f"   距离: {offset_info['pixel']['distance']:.1f}px, {offset_info['angle']['distance']:.3f}°")
        
        # 验证准星位置是否正确
        expected_crosshair_x = case['crosshair_x'] if case['crosshair_x'] is not None else 160.0
        expected_crosshair_y = case['crosshair_y'] if case['crosshair_y'] is not None else 160.0
        
        if (abs(crosshair_used['x'] - expected_crosshair_x) < 0.001 and 
            abs(crosshair_used['y'] - expected_crosshair_y) < 0.001):
            print("   ✅ 准星位置正确")
        else:
            print(f"   ❌ 准星位置错误！期望: ({expected_crosshair_x}, {expected_crosshair_y})")

def test_dynamic_tracking_system():
    """测试动态跟踪系统的准星位置传递"""
    print("\n🎯 测试动态跟踪系统")
    print("=" * 50)
    
    # 获取瞄准系统
    aiming_system = get_aiming_system()
    
    # 测试静态瞄准
    print("\n📍 测试静态瞄准...")
    target_x, target_y = 25.3, 104.0
    crosshair_x, crosshair_y = 1280.0, 800.0
    
    print(f"目标位置: ({target_x}, {target_y})")
    print(f"准星位置: ({crosshair_x}, {crosshair_y})")
    
    # 调用静态瞄准方法
    try:
        aiming_system._static_aim(target_x, target_y, crosshair_x, crosshair_y)
        print("✅ 静态瞄准方法调用成功")
    except Exception as e:
        print(f"❌ 静态瞄准方法调用失败: {e}")

if __name__ == "__main__":
    test_crosshair_position_fix()
    test_dynamic_tracking_system()
    
    print("\n🎉 测试完成！")