#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
屏幕分辨率检测和截图区域计算测试脚本
"""

def test_screen_resolution():
    """测试屏幕分辨率检测"""
    print("=== 屏幕分辨率检测测试 ===")
    
    try:
        import win32api
        screen_width = win32api.GetSystemMetrics(0)
        screen_height = win32api.GetSystemMetrics(1)
        print(f"✅ 检测到屏幕分辨率: {screen_width}x{screen_height}")
    except ImportError:
        print("❌ win32api模块不可用")
        return False, 0, 0
    
    return True, screen_width, screen_height

def calculate_capture_region(screen_width, screen_height, capture_size=640):
    """计算截图区域坐标"""
    print(f"\n=== 计算{capture_size}x{capture_size}截图区域 ===")
    
    # 计算屏幕中心
    screen_center_x = screen_width // 2
    screen_center_y = screen_height // 2
    print(f"屏幕中心: ({screen_center_x}, {screen_center_y})")
    
    # 计算截图区域边界
    half_capture = capture_size // 2
    
    left = screen_center_x - half_capture
    top = screen_center_y - half_capture
    right = left + capture_size
    bottom = top + capture_size
    
    print(f"截图区域坐标:")
    print(f"  左上角: ({left}, {top})")
    print(f"  右下角: ({right}, {bottom})")
    print(f"  区域大小: {right-left}x{bottom-top}")
    print(f"  完整坐标: ({left}, {top}, {right}, {bottom})")
    
    return left, top, right, bottom

def test_enhanced_detection_config():
    """测试增强检测配置"""
    print(f"\n=== 测试增强检测配置 ===")
    
    try:
        from enhanced_detection_config import EnhancedDetectionConfig
        
        config = EnhancedDetectionConfig()
        print(f"配置信息:")
        print(f"  CAPTURE_SIZE: {config.CAPTURE_SIZE}")
        print(f"  ENHANCEMENT_FACTOR: {config.ENHANCEMENT_FACTOR}")
        print(f"  MODEL_INPUT_SIZE: {config.MODEL_INPUT_SIZE}")
        print(f"  SCALE_FACTOR: {config.SCALE_FACTOR}")
        
        # 测试截图区域计算
        region = config.get_screen_center_region()
        print(f"  计算的截图区域: {region}")
        
        return True, config
    except Exception as e:
        print(f"❌ 增强检测配置测试失败: {e}")
        return False, None

if __name__ == "__main__":
    print("🔍 屏幕分辨率和截图区域测试")
    print("=" * 50)
    
    # 测试屏幕分辨率检测
    success, width, height = test_screen_resolution()
    
    if success:
        # 计算截图区域
        calculate_capture_region(width, height, 640)
        
        # 测试增强检测配置
        config_success, config = test_enhanced_detection_config()
        
        if config_success:
            print(f"\n✅ 所有测试通过")
        else:
            print(f"\n❌ 增强检测配置测试失败")
    else:
        print(f"\n❌ 屏幕分辨率检测失败")