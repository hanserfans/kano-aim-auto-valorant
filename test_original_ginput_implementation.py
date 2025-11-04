#!/usr/bin/env python3
"""
基于原始g-input实现的G-Hub测试脚本
使用完全相同的代码结构和数据处理方式
"""

import sys
import os
import time
import ctypes
import win32file
import ctypes.wintypes as wintypes
from ctypes import windll

def clamp_char(value: int) -> int:
    """限制值到有符号字节范围"""
    return max(-128, min(127, value))

def _DeviceIoControl(devhandle, ioctl, inbuf, inbufsiz, outbuf, outbufsiz):
    """DeviceIoControl包装函数"""
    DeviceIoControl_Fn = windll.kernel32.DeviceIoControl
    DeviceIoControl_Fn.argtypes = [
        wintypes.HANDLE,
        wintypes.DWORD,
        wintypes.LPVOID,
        wintypes.DWORD,
        wintypes.LPVOID,
        wintypes.DWORD,
        ctypes.POINTER(wintypes.DWORD),
        wintypes.LPVOID
    ]
    DeviceIoControl_Fn.restype = wintypes.BOOL
    
    dwBytesReturned = wintypes.DWORD(0)
    lpBytesReturned = ctypes.byref(dwBytesReturned)
    status = DeviceIoControl_Fn(
        int(devhandle),
        ioctl,
        inbuf,
        inbufsiz,
        outbuf,
        outbufsiz,
        lpBytesReturned,
        None
    )
    return status, dwBytesReturned

class MOUSE_IO(ctypes.Structure):
    """原始g-input的MOUSE_IO结构"""
    _fields_ = [
        ("button", ctypes.c_char),
        ("x", ctypes.c_char),
        ("y", ctypes.c_char),
        ("wheel", ctypes.c_char),
        ("unk1", ctypes.c_char)
    ]

# 全局变量
handle = 0
found = False

def device_initialize(device_name: str) -> bool:
    """初始化设备"""
    global handle
    try:
        handle = win32file.CreateFileW(
            device_name,
            win32file.GENERIC_WRITE,
            0,
            None,
            win32file.OPEN_ALWAYS,
            win32file.FILE_ATTRIBUTE_NORMAL,
            0
        )
    except Exception as e:
        return False
    return bool(handle)

def mouse_open() -> bool:
    """打开G-Hub鼠标设备"""
    global found
    global handle

    if found and handle:
        return True

    for i in range(1, 10):
        devpath = f'\\??\\ROOT#SYSTEM#000{i}#' + '{1abc05c0-c378-41b9-9cef-df1aba82b015}'
        if device_initialize(devpath):
            found = True
            return True
        if i == 10:
            print('Failed to initialize device.')

    return False

def call_mouse(buffer: MOUSE_IO) -> bool:
    """发送鼠标输入到设备"""
    global handle
    status, _ = _DeviceIoControl(
        handle, 
        0x2a2010,
        ctypes.c_void_p(ctypes.addressof(buffer)),
        ctypes.sizeof(buffer),
        None,
        0, 
    )
    if not status:
        print("DeviceIoControl failed to send mouse input.")
    return status

def mouse_close() -> None:
    """关闭设备句柄"""
    global handle
    if handle:
        win32file.CloseHandle(int(handle))
        handle = 0

def mouse_move(button: int, x: int, y: int, wheel: int) -> None:
    """
    发送单个相对鼠标输入到GHUB设备
    完全基于原始g-input实现
    """
    global handle

    x_clamped = clamp_char(x)
    y_clamped = clamp_char(y)
    btn_byte   = clamp_char(button)
    wheel_byte = clamp_char(wheel)

    io = MOUSE_IO()
    # c_char expects a bytes object of length 1 or an int in the range -128..127:
    io.button = ctypes.c_char(btn_byte.to_bytes(1, 'little', signed=True))
    io.x      = ctypes.c_char(x_clamped.to_bytes(1, 'little', signed=True))
    io.y      = ctypes.c_char(y_clamped.to_bytes(1, 'little', signed=True))
    io.wheel  = ctypes.c_char(wheel_byte.to_bytes(1, 'little', signed=True))
    io.unk1   = ctypes.c_char(b'\x00')

    if not call_mouse(io):
        mouse_close()
        if not mouse_open():
            print("Failed to reinitialize device after error.")

def check_admin_privileges():
    """检查管理员权限"""
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def test_ghub_initialization():
    """测试G-Hub初始化"""
    print("🔧 测试G-Hub初始化")
    print("=" * 40)
    
    # 检查管理员权限
    is_admin = check_admin_privileges()
    print(f"管理员权限: {'✅' if is_admin else '❌'}")
    
    if not is_admin:
        print("⚠️  建议以管理员权限运行以获得最佳结果")
    
    # 尝试打开设备
    success = mouse_open()
    print(f"G-Hub设备打开: {'✅' if success else '❌'}")
    print(f"设备句柄: {handle}")
    print(f"设备状态: {'已找到' if found else '未找到'}")
    
    return success

def test_basic_movement():
    """测试基本鼠标移动"""
    print("\n🎯 测试基本鼠标移动")
    print("=" * 40)
    
    if not found:
        print("❌ 设备未初始化，跳过测试")
        return False
    
    test_cases = [
        (0, 10, 0, 0, "右移10像素"),
        (0, -10, 0, 0, "左移10像素"),
        (0, 0, 10, 0, "下移10像素"),
        (0, 0, -10, 0, "上移10像素"),
        (0, 5, 5, 0, "右下移动"),
        (0, -5, -5, 0, "左上移动")
    ]
    
    success_count = 0
    
    for button, x, y, wheel, description in test_cases:
        print(f"测试: {description}")
        try:
            mouse_move(button, x, y, wheel)
            print(f"   ✅ 成功")
            success_count += 1
            time.sleep(0.1)  # 短暂延迟
        except Exception as e:
            print(f"   ❌ 失败: {e}")
    
    print(f"\n📊 基本移动测试结果: {success_count}/{len(test_cases)} 成功")
    return success_count == len(test_cases)

def test_click_operations():
    """测试点击操作"""
    print("\n🖱️  测试点击操作")
    print("=" * 40)
    
    if not found:
        print("❌ 设备未初始化，跳过测试")
        return False
    
    click_tests = [
        (1, 0, 0, 0, "左键点击"),
        (2, 0, 0, 0, "右键点击"),
        (4, 0, 0, 0, "中键点击"),
        (0, 0, 0, 1, "滚轮向上"),
        (0, 0, 0, -1, "滚轮向下")
    ]
    
    success_count = 0
    
    for button, x, y, wheel, description in click_tests:
        print(f"测试: {description}")
        try:
            mouse_move(button, x, y, wheel)
            print(f"   ✅ 成功")
            success_count += 1
            time.sleep(0.2)  # 稍长延迟避免误操作
        except Exception as e:
            print(f"   ❌ 失败: {e}")
    
    print(f"\n📊 点击测试结果: {success_count}/{len(click_tests)} 成功")
    return success_count == len(click_tests)

def test_continuous_movement():
    """测试连续移动"""
    print("\n🔄 测试连续移动")
    print("=" * 40)
    
    if not found:
        print("❌ 设备未初始化，跳过测试")
        return False
    
    print("执行圆形移动模式...")
    
    try:
        # 圆形移动模式
        import math
        radius = 20
        steps = 16
        
        for i in range(steps):
            angle = 2 * math.pi * i / steps
            x = int(radius * math.cos(angle) / 4)  # 缩小移动幅度
            y = int(radius * math.sin(angle) / 4)
            
            mouse_move(0, x, y, 0)
            time.sleep(0.05)
        
        print("✅ 连续移动测试完成")
        return True
        
    except Exception as e:
        print(f"❌ 连续移动测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("🔍 原始G-Input实现测试")
    print("=" * 50)
    
    # 执行所有测试
    results = {}
    
    results['init'] = test_ghub_initialization()
    
    if results['init']:
        results['basic'] = test_basic_movement()
        results['click'] = test_click_operations()
        results['continuous'] = test_continuous_movement()
    else:
        print("\n❌ 初始化失败，跳过其他测试")
        results['basic'] = False
        results['click'] = False
        results['continuous'] = False
    
    # 清理
    mouse_close()
    
    # 总结报告
    print("\n📊 测试总结")
    print("=" * 50)
    
    print(f"G-Hub初始化: {'✅' if results['init'] else '❌'}")
    print(f"基本移动: {'✅' if results['basic'] else '❌'}")
    print(f"点击操作: {'✅' if results['click'] else '❌'}")
    print(f"连续移动: {'✅' if results['continuous'] else '❌'}")
    
    total_success = sum(results.values())
    total_tests = len(results)
    
    print(f"\n🎯 总体成功率: {total_success}/{total_tests} ({total_success/total_tests*100:.1f}%)")
    
    if total_success == total_tests:
        print("🎉 所有测试通过！G-Hub驱动工作正常")
    else:
        print("⚠️  部分测试失败，请检查G-Hub安装和设备连接")

if __name__ == "__main__":
    main()