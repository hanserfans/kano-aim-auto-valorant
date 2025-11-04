#!/usr/bin/env python3
"""
测试用户提供的直接G-Hub鼠标控制方式
使用原始g-input项目的直接调用方法
"""

import sys
import os
import time
import win32api

# 添加原始g-input路径
original_ginput_path = os.path.join(os.path.dirname(__file__), 'mouse_driver', 'g-input-main', 'g-input-main')
sys.path.insert(0, original_ginput_path)

try:
    import mouse as GHUB
    print("✅ 成功导入原始g-input mouse模块")
except ImportError as e:
    print(f"❌ 导入原始g-input mouse模块失败: {e}")
    sys.exit(1)

def enabled():
    """检测右键是否按下 - 用户提供的触发条件"""
    return win32api.GetKeyState(0x02) in (-127, -128)  # 0x02 is right click

def test_direct_approach():
    """测试直接调用方式"""
    print("🔧 测试直接G-Hub鼠标控制方式")
    print("=" * 50)
    
    # 初始化鼠标 - 用户代码中的方式
    print("🔌 初始化G-Hub鼠标...")
    GHUB.mouse_open()  # initialize mouse
    time.sleep(1)
    
    # 检查设备状态
    print(f"设备状态: {'✅ 已找到' if GHUB.found else '❌ 未找到'}")
    print(f"设备句柄: {GHUB.handle}")
    
    if not GHUB.found:
        print("❌ G-Hub设备未找到，无法进行测试")
        return False
    
    print("\n🧪 测试基本鼠标移动...")
    print("提示: 按住右键来触发鼠标移动测试")
    print("按 Ctrl+C 退出测试")
    
    # 测试参数 - 用户代码中的坐标
    x, y = 1, 1  # sample coordinates to move the mouse to
    
    test_count = 0
    success_count = 0
    
    try:
        while test_count < 10:  # 限制测试次数
            if enabled():  # 检测右键按下
                print(f"测试 {test_count + 1}: 移动鼠标 ({x}, {y})")
                
                try:
                    # 直接调用 - 用户提供的方式
                    GHUB.mouse_move(0, x, y, 0)
                    success_count += 1
                    print(f"  ✅ 移动成功")
                    
                    # 稍微增加移动距离以便观察
                    x = (x % 10) + 1
                    y = (y % 10) + 1
                    
                except Exception as e:
                    print(f"  ❌ 移动失败: {e}")
                
                test_count += 1
                time.sleep(0.5)  # 避免过快触发
            
            time.sleep(0.1)  # 短暂延迟
            
    except KeyboardInterrupt:
        print("\n⏹️  测试被用户中断")
    
    print(f"\n📊 测试结果: {success_count}/{test_count} 成功")
    return success_count > 0

def test_continuous_movement():
    """测试连续移动模式"""
    print("\n🔄 测试连续移动模式...")
    print("按住右键进行连续移动，松开停止")
    print("按 Ctrl+C 退出")
    
    try:
        while True:
            if enabled():
                # 连续小幅移动
                GHUB.mouse_move(0, 2, 0, 0)  # 向右移动2像素
                time.sleep(0.05)
            else:
                time.sleep(0.1)
                
    except KeyboardInterrupt:
        print("\n⏹️  连续移动测试结束")

if __name__ == "__main__":
    print("🎯 直接G-Hub鼠标控制方式测试")
    print("基于用户提供的代码示例")
    print("=" * 50)
    
    # 测试基本功能
    if test_direct_approach():
        print("\n✅ 直接调用方式工作正常！")
        
        # 询问是否进行连续移动测试
        try:
            response = input("\n是否进行连续移动测试？(y/n): ").lower()
            if response == 'y':
                test_continuous_movement()
        except KeyboardInterrupt:
            pass
    else:
        print("\n❌ 直接调用方式存在问题")
    
    print("\n🏁 测试完成")