#!/usr/bin/env python3
"""
测试修复后的鼠标移动功能
"""

import sys
import os
import time
import ctypes

# 添加mouse_driver目录到路径
sys.path.append(os.path.join(os.path.dirname(__file__), 'mouse_driver'))

def test_fixed_mousemove():
    """测试修复后的鼠标移动功能"""
    print("🔧 测试修复后的鼠标移动功能")
    print("=" * 40)
    
    try:
        # 检查管理员权限
        is_admin = ctypes.windll.shell32.IsUserAnAdmin()
        print(f"管理员权限: {'✅ 是' if is_admin else '❌ 否'}")
        
        # 导入鼠标驱动模块
        from MouseMove import device_initialize, call_mouse, MOUSE_IO, clamp_char, handle, found
        import MouseMove
        
        print(f"设备状态: {'✅ 已找到' if MouseMove.found else '❌ 未找到'}")
        print(f"设备句柄: {MouseMove.handle}")
        
        if not MouseMove.found:
            print("❌ 设备未初始化，无法进行测试")
            return False
        
        # 测试基本移动
        print("\n🧪 测试基本鼠标移动...")
        
        # 创建MOUSE_IO结构
        io = MOUSE_IO()
        
        # 测试向右移动10像素
        print("测试1: 向右移动10像素")
        x_clamped = clamp_char(10)
        y_clamped = clamp_char(0)
        btn_byte = clamp_char(0)
        wheel_byte = clamp_char(0)
        
        io.button = btn_byte.to_bytes(1, 'little', signed=True)
        io.x = x_clamped.to_bytes(1, 'little', signed=True)
        io.y = y_clamped.to_bytes(1, 'little', signed=True)
        io.wheel = wheel_byte.to_bytes(1, 'little', signed=True)
        io.unk1 = b'\x00'
        
        print(f"  MOUSE_IO数据:")
        print(f"    button: {io.button}")
        print(f"    x: {io.x}")
        print(f"    y: {io.y}")
        print(f"    wheel: {io.wheel}")
        print(f"    unk1: {io.unk1}")
        
        success = call_mouse(io)
        print(f"  结果: {'✅ 成功' if success else '❌ 失败'}")
        
        if success:
            time.sleep(0.1)
            
            # 测试向下移动10像素
            print("测试2: 向下移动10像素")
            io.x = clamp_char(0).to_bytes(1, 'little', signed=True)
            io.y = clamp_char(10).to_bytes(1, 'little', signed=True)
            
            success2 = call_mouse(io)
            print(f"  结果: {'✅ 成功' if success2 else '❌ 失败'}")
            
            if success2:
                print("\n🎉 鼠标移动功能修复成功！")
                return True
        
        print("\n❌ 鼠标移动功能仍有问题")
        return False
        
    except Exception as e:
        print(f"❌ 测试过程中发生错误: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主函数"""
    print("🔧 修复后的鼠标移动测试")
    print("=" * 50)
    
    success = test_fixed_mousemove()
    
    if success:
        print("\n✅ 测试成功！鼠标移动功能已修复")
    else:
        print("\n❌ 测试失败，需要进一步调试")
        print("💡 可能的问题:")
        print("   1. 需要管理员权限")
        print("   2. G-Hub软件未运行")
        print("   3. 设备驱动问题")
        print("   4. 控制代码不正确")

if __name__ == "__main__":
    main()