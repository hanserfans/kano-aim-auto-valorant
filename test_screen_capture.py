#!/usr/bin/env python3
"""
简化的屏幕捕获测试脚本
测试bettercam和dxcam的基本功能，避免GPU优化冲突
"""

import sys
import time

# 测试region参数
region = (1120, 641, 1440, 961)
print(f"测试region: {region}")
print(f"region类型: {type(region)}")
print(f"region长度: {len(region)}")
print(f"所有元素都是int: {all(isinstance(x, int) for x in region)}")

# 测试bettercam
print("\n=== 测试 bettercam ===")
try:
    import bettercam
    print("bettercam导入成功")
    
    # 尝试最简单的创建方式
    try:
        print("尝试创建bettercam...")
        camera = bettercam.create()
        print(f"默认创建成功: {camera}")
        if camera:
            camera.release()
    except Exception as e:
        print(f"默认创建失败: {e}")
    
    # 尝试带region的创建
    try:
        print("尝试带region创建bettercam...")
        camera = bettercam.create(region=region)
        print(f"带region创建成功: {camera}")
        if camera:
            camera.release()
    except Exception as e:
        print(f"带region创建失败: {e}")
        print(f"错误类型: {type(e).__name__}")
        
except ImportError as e:
    print(f"bettercam导入失败: {e}")

# 测试dxcam
print("\n=== 测试 dxcam ===")
try:
    import dxcam
    print("dxcam导入成功")
    
    # 检查可用设备
    try:
        devices = dxcam.device_info()
        print(f"可用设备: {devices}")
    except Exception as e:
        print(f"获取设备信息失败: {e}")
    
    # 尝试最简单的创建方式
    try:
        print("尝试创建dxcam...")
        camera = dxcam.create()
        print(f"默认创建成功: {camera}")
        if camera:
            camera.release()
    except Exception as e:
        print(f"默认创建失败: {e}")
        print(f"错误类型: {type(e).__name__}")
    
    # 尝试带region的创建
    try:
        print("尝试带region创建dxcam...")
        camera = dxcam.create(region=region)
        print(f"带region创建成功: {camera}")
        if camera:
            camera.release()
    except Exception as e:
        print(f"带region创建失败: {e}")
        print(f"错误类型: {type(e).__name__}")
        
except ImportError as e:
    print(f"dxcam导入失败: {e}")

# 测试mss作为备选方案
print("\n=== 测试 mss (备选方案) ===")
try:
    import mss
    print("mss导入成功")
    
    with mss.mss() as sct:
        # 获取屏幕信息
        monitors = sct.monitors
        print(f"检测到 {len(monitors)} 个显示器")
        
        # 测试截图
        monitor = {"top": region[1], "left": region[0], 
                  "width": region[2] - region[0], "height": region[3] - region[1]}
        print(f"测试截图区域: {monitor}")
        
        screenshot = sct.grab(monitor)
        print(f"截图成功: {screenshot.size}")
        
except ImportError as e:
    print(f"mss导入失败: {e}")
except Exception as e:
    print(f"mss测试失败: {e}")

print("\n=== 测试完成 ===")