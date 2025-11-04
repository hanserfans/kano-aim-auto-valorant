#!/usr/bin/env python3
"""
可视化鼠标移动测试
创建明显可见的鼠标移动来验证G-Hub驱动是否真正工作
"""

import sys
import os
import time
import ctypes
from ctypes import wintypes

# 添加mouse_driver路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'mouse_driver'))

try:
    import MouseMove
    print("✓ 成功导入MouseMove模块")
except ImportError as e:
    print(f"✗ 导入MouseMove模块失败: {e}")
    sys.exit(1)

# Windows API函数获取鼠标位置
user32 = ctypes.windll.user32

class POINT(ctypes.Structure):
    _fields_ = [("x", ctypes.c_long), ("y", ctypes.c_long)]

def get_cursor_pos():
    """获取当前鼠标位置"""
    pt = POINT()
    user32.GetCursorPos(ctypes.byref(pt))
    return pt.x, pt.y

def test_large_visible_movements():
    """测试大幅度可见移动"""
    print("\n=== 大幅度可见移动测试 ===")
    
    # 检查设备连接
    if not MouseMove.found or not MouseMove.handle:
        print("尝试连接G-Hub设备...")
        if not MouseMove.mouse_open():
            print("✗ G-Hub设备连接失败")
            return False
    
    print("✓ G-Hub设备已连接")
    
    # 获取初始位置
    start_x, start_y = get_cursor_pos()
    print(f"初始鼠标位置: ({start_x}, {start_y})")
    
    # 大幅度移动测试
    large_movements = [
        ("向右移动500像素", 500, 0),
        ("向下移动300像素", 0, 300),
        ("向左移动500像素", -500, 0),
        ("向上移动300像素", 0, -300),
        ("大对角移动", 400, 400),
        ("回到起始位置", -400, -400),
    ]
    
    for i, (desc, dx, dy) in enumerate(large_movements):
        print(f"\n第{i+1}步: {desc}")
        
        # 获取移动前位置
        before_x, before_y = get_cursor_pos()
        print(f"移动前位置: ({before_x}, {before_y})")
        
        # 执行移动
        try:
            MouseMove.ghub_move(dx, dy)
            print(f"执行: ghub_move({dx}, {dy})")
        except Exception as e:
            print(f"✗ 移动失败: {e}")
            return False
        
        # 等待一下让移动完成
        time.sleep(0.5)
        
        # 获取移动后位置
        after_x, after_y = get_cursor_pos()
        print(f"移动后位置: ({after_x}, {after_y})")
        
        # 计算实际移动距离
        actual_dx = after_x - before_x
        actual_dy = after_y - before_y
        print(f"实际移动: ({actual_dx}, {actual_dy})")
        
        # 检查是否有移动
        if actual_dx == 0 and actual_dy == 0:
            print("⚠️  警告: 鼠标位置没有变化！")
        else:
            print("✓ 检测到鼠标移动")
        
        # 等待用户观察
        input("按Enter继续下一个测试...")
    
    return True

def test_step_by_step_movement():
    """逐步移动测试"""
    print("\n=== 逐步移动测试 ===")
    print("将进行逐步移动，每次移动100像素")
    
    movements = [
        (100, 0),   # 右
        (0, 100),   # 下
        (-100, 0),  # 左
        (0, -100),  # 上
    ]
    
    for i, (dx, dy) in enumerate(movements):
        direction = ["右", "下", "左", "上"][i]
        print(f"\n步骤 {i+1}: 向{direction}移动100像素")
        
        # 获取移动前位置
        before_x, before_y = get_cursor_pos()
        print(f"当前位置: ({before_x}, {before_y})")
        
        # 执行移动
        MouseMove.ghub_move(dx, dy)
        time.sleep(1)  # 等待更长时间
        
        # 获取移动后位置
        after_x, after_y = get_cursor_pos()
        print(f"新位置: ({after_x}, {after_y})")
        
        # 计算移动
        actual_dx = after_x - before_x
        actual_dy = after_y - before_y
        
        if actual_dx != 0 or actual_dy != 0:
            print(f"✓ 成功移动: ({actual_dx}, {actual_dy})")
        else:
            print("✗ 没有检测到移动")
        
        input("按Enter继续...")

def test_continuous_monitoring():
    """连续监控测试"""
    print("\n=== 连续监控测试 ===")
    print("将连续执行小移动并监控位置变化")
    
    print("开始连续移动测试（按Ctrl+C停止）...")
    
    try:
        for i in range(20):
            # 获取当前位置
            x, y = get_cursor_pos()
            print(f"第{i+1}次 - 当前位置: ({x}, {y})", end=" -> ")
            
            # 执行小移动
            move_x = 10 if i % 2 == 0 else -10
            move_y = 10 if i % 4 < 2 else -10
            
            MouseMove.ghub_move(move_x, move_y)
            time.sleep(0.3)
            
            # 检查新位置
            new_x, new_y = get_cursor_pos()
            print(f"新位置: ({new_x}, {new_y})")
            
            if new_x != x or new_y != y:
                print("  ✓ 检测到移动")
            else:
                print("  ✗ 没有移动")
    
    except KeyboardInterrupt:
        print("\n用户停止测试")

def diagnose_ghub_connection():
    """诊断G-Hub连接"""
    print("\n=== G-Hub连接诊断 ===")
    
    # 检查模块状态
    print(f"MouseMove.found: {MouseMove.found}")
    print(f"MouseMove.handle: {MouseMove.handle}")
    
    # 尝试重新连接
    print("尝试重新连接...")
    result = MouseMove.mouse_open()
    print(f"重连结果: {result}")
    print(f"新的found状态: {MouseMove.found}")
    print(f"新的handle状态: {MouseMove.handle}")
    
    # 测试基本调用
    print("测试基本mouse_move调用...")
    try:
        MouseMove._mouse_move_internal(0, 1, 1, 0)
        print("✓ _mouse_move_internal调用成功")
    except Exception as e:
        print(f"✗ _mouse_move_internal调用失败: {e}")
    
    try:
        MouseMove.ghub_move(1, 1)
        print("✓ ghub_move调用成功")
    except Exception as e:
        print(f"✗ ghub_move调用失败: {e}")

def main():
    """主函数"""
    print("可视化鼠标移动测试")
    print("=" * 50)
    
    # 诊断连接
    diagnose_ghub_connection()
    
    # 获取初始鼠标位置
    initial_x, initial_y = get_cursor_pos()
    print(f"\n测试开始时鼠标位置: ({initial_x}, {initial_y})")
    
    while True:
        print("\n请选择测试类型:")
        print("1. 大幅度可见移动测试")
        print("2. 逐步移动测试") 
        print("3. 连续监控测试")
        print("4. 重新诊断连接")
        print("5. 退出")
        
        choice = input("请输入选择 (1-5): ").strip()
        
        if choice == "1":
            test_large_visible_movements()
        elif choice == "2":
            test_step_by_step_movement()
        elif choice == "3":
            test_continuous_monitoring()
        elif choice == "4":
            diagnose_ghub_connection()
        elif choice == "5":
            break
        else:
            print("无效选择，请重试")
    
    # 清理
    try:
        MouseMove.mouse_close()
        print("\n设备连接已关闭")
    except:
        pass

if __name__ == "__main__":
    main()