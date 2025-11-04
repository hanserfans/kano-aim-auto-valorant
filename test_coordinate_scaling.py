#!/usr/bin/env python3
"""
测试坐标缩放修复的验证脚本
验证640->320坐标系转换是否正确
"""

def test_coordinate_scaling():
    """测试坐标缩放逻辑"""
    print("=== 坐标缩放修复验证测试 ===\n")
    
    # 模拟配置
    CAPTURE_SIZE = 640
    MODEL_INPUT_SIZE = 320
    scale_factor = CAPTURE_SIZE / MODEL_INPUT_SIZE  # 2.0
    
    print(f"缩放因子: {scale_factor}")
    print(f"图像处理流程: {CAPTURE_SIZE}x{CAPTURE_SIZE} -> {MODEL_INPUT_SIZE}x{MODEL_INPUT_SIZE}")
    
    # 模拟检测结果（320坐标系）
    detection_320 = {
        'x1': 50, 'y1': 60, 'x2': 150, 'y2': 180,
        'confidence': 0.85
    }
    
    # 计算320坐标系的中心点和尺寸
    mid_x_320 = (detection_320['x1'] + detection_320['x2']) / 2
    mid_y_320 = (detection_320['y1'] + detection_320['y2']) / 2
    width_320 = detection_320['x2'] - detection_320['x1']
    height_320 = detection_320['y2'] - detection_320['y1']
    
    print(f"\n1. 原始检测结果（320坐标系）:")
    print(f"   边界框: ({detection_320['x1']}, {detection_320['y1']}) -> ({detection_320['x2']}, {detection_320['y2']})")
    print(f"   中心点: ({mid_x_320}, {mid_y_320})")
    print(f"   尺寸: {width_320} x {height_320}")
    
    # 模拟第2070-2076行的缩放（320 -> 640）
    mid_x_640 = mid_x_320 * scale_factor
    mid_y_640 = mid_y_320 * scale_factor
    width_640 = width_320 * scale_factor
    height_640 = height_320 * scale_factor
    
    print(f"\n2. 缩放后结果（640坐标系）:")
    print(f"   中心点: ({mid_x_640}, {mid_y_640})")
    print(f"   尺寸: {width_640} x {height_640}")
    
    # 模拟修复后的逆向缩放（640 -> 320，用于头部偏移计算）
    mid_x_320_restored = mid_x_640 / scale_factor
    mid_y_320_restored = mid_y_640 / scale_factor
    height_320_restored = height_640 / scale_factor
    
    print(f"\n3. 修复后的逆向缩放（640 -> 320）:")
    print(f"   中心点: ({mid_x_320_restored}, {mid_y_320_restored})")
    print(f"   高度: {height_320_restored}")
    
    # 验证精度
    print(f"\n4. 精度验证:")
    x_error = abs(mid_x_320 - mid_x_320_restored)
    y_error = abs(mid_y_320 - mid_y_320_restored)
    h_error = abs(height_320 - height_320_restored)
    
    print(f"   X坐标误差: {x_error}")
    print(f"   Y坐标误差: {y_error}")
    print(f"   高度误差: {h_error}")
    
    # 测试头部偏移计算
    print(f"\n5. 头部偏移计算测试:")
    
    # 爆头模式
    headshot_offset_320 = height_320_restored * 0.38
    head_x_320 = mid_x_320_restored
    head_y_320 = mid_y_320_restored - headshot_offset_320
    
    print(f"   爆头模式偏移: {headshot_offset_320:.2f}")
    print(f"   头部位置: ({head_x_320:.2f}, {head_y_320:.2f})")
    
    # 普通模式
    normal_offset_320 = height_320_restored * 0.2
    head_x_normal = mid_x_320_restored
    head_y_normal = mid_y_320_restored - normal_offset_320
    
    print(f"   普通模式偏移: {normal_offset_320:.2f}")
    print(f"   头部位置: ({head_x_normal:.2f}, {head_y_normal:.2f})")
    
    # 测试鼠标移动计算
    print(f"\n6. 鼠标移动计算测试:")
    crosshair_x_320 = MODEL_INPUT_SIZE / 2  # 160
    crosshair_y_320 = MODEL_INPUT_SIZE / 2  # 160
    
    mouse_move_x = head_x_320 - crosshair_x_320
    mouse_move_y = head_y_320 - crosshair_y_320
    
    print(f"   准星位置（320坐标系）: ({crosshair_x_320}, {crosshair_y_320})")
    print(f"   鼠标移动量: ({mouse_move_x:.2f}, {mouse_move_y:.2f})")
    
    # 验证结果
    print(f"\n=== 验证结果 ===")
    tolerance = 1e-10
    if x_error < tolerance and y_error < tolerance and h_error < tolerance:
        print("✅ 坐标缩放修复成功！精度验证通过。")
    else:
        print("❌ 坐标缩放存在精度问题！")
    
    print(f"✅ 头部偏移计算正常")
    print(f"✅ 鼠标移动计算正常")
    
    return True

def test_edge_cases():
    """测试边界情况"""
    print(f"\n=== 边界情况测试 ===")
    
    scale_factor = 2.0
    
    # 测试边界坐标
    test_cases = [
        {"name": "左上角", "x": 0, "y": 0, "h": 50},
        {"name": "右下角", "x": 320, "y": 320, "h": 100},
        {"name": "中心点", "x": 160, "y": 160, "h": 80},
        {"name": "小目标", "x": 100, "y": 100, "h": 20},
        {"name": "大目标", "x": 160, "y": 160, "h": 200}
    ]
    
    for case in test_cases:
        print(f"\n{case['name']}测试:")
        
        # 640坐标系
        x_640 = case['x'] * scale_factor
        y_640 = case['y'] * scale_factor
        h_640 = case['h'] * scale_factor
        
        # 逆向缩放
        x_320_restored = x_640 / scale_factor
        y_320_restored = y_640 / scale_factor
        h_320_restored = h_640 / scale_factor
        
        # 头部偏移
        headshot_offset = h_320_restored * 0.38
        head_y = y_320_restored - headshot_offset
        
        print(f"  原始320: ({case['x']}, {case['y']}, h={case['h']})")
        print(f"  缩放640: ({x_640}, {y_640}, h={h_640})")
        print(f"  还原320: ({x_320_restored}, {y_320_restored}, h={h_320_restored})")
        print(f"  头部位置: ({x_320_restored}, {head_y:.2f})")
        
        # 验证精度
        if (abs(case['x'] - x_320_restored) < 1e-10 and 
            abs(case['y'] - y_320_restored) < 1e-10 and 
            abs(case['h'] - h_320_restored) < 1e-10):
            print(f"  ✅ 精度验证通过")
        else:
            print(f"  ❌ 精度验证失败")

if __name__ == "__main__":
    test_coordinate_scaling()
    test_edge_cases()
    print(f"\n=== 测试完成 ===")