#!/usr/bin/env python3
"""
测试真实鼠标移动功能
验证修复后的G-Hub驱动是否能正确控制鼠标移动
"""

import sys
import os
import time
import threading
from datetime import datetime

# 添加mouse_driver路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'mouse_driver'))

try:
    from mouse_driver.MouseMove import ghub_move, ghub_click, initialize_mouse, close_mouse
    print("✓ 成功导入MouseMove模块")
except ImportError as e:
    print(f"✗ 导入MouseMove模块失败: {e}")
    sys.exit(1)

def wait_for_user_input(prompt, timeout=10):
    """等待用户输入，带超时"""
    print(f"{prompt} (按Enter继续，或等待{timeout}秒自动继续)")
    
    def input_thread():
        try:
            input()
        except:
            pass
    
    thread = threading.Thread(target=input_thread)
    thread.daemon = True
    thread.start()
    thread.join(timeout)

def test_basic_movements():
    """测试基本移动功能"""
    print("\n=== 基本移动测试 ===")
    
    print("✓ G-Hub设备已连接")
    
    # 基本移动测试
    movements = [
        ("右移50像素", 50, 0),
        ("下移50像素", 0, 50),
        ("左移50像素", -50, 0),
        ("上移50像素", 0, -50),
        ("对角移动(30,30)", 30, 30),
        ("反向对角(-30,-30)", -30, -30),
    ]
    
    for desc, x, y in movements:
        print(f"\n测试: {desc}")
        wait_for_user_input("请观察鼠标是否准备移动", 3)
        
        try:
            ghub_move(x, y)
            print(f"✓ 执行成功: ghub_move({x}, {y})")
            time.sleep(1)  # 给用户时间观察
        except Exception as e:
            print(f"✗ 执行失败: {e}")
            return False
    
    return True

def test_precision_movements():
    """测试精确移动"""
    print("\n=== 精确移动测试 ===")
    
    # 小幅度移动测试
    small_movements = [
        ("微移右1像素", 1, 0),
        ("微移下1像素", 0, 1),
        ("微移左1像素", -1, 0),
        ("微移上1像素", 0, -1),
    ]
    
    print("开始微小移动测试（请仔细观察鼠标指针）")
    wait_for_user_input("准备开始微移测试", 3)
    
    for desc, x, y in small_movements:
        print(f"执行: {desc}")
        try:
            ghub_move(x, y)
            time.sleep(0.5)
        except Exception as e:
            print(f"✗ {desc} 失败: {e}")
            return False
    
    print("✓ 微移测试完成")
    return True

def test_large_movements():
    """测试大幅度移动"""
    print("\n=== 大幅度移动测试 ===")
    
    large_movements = [
        ("大幅右移200像素", 200, 0),
        ("大幅下移200像素", 0, 200),
        ("大幅左移200像素", -200, 0),
        ("大幅上移200像素", 0, -200),
        ("大对角移动(150,150)", 150, 150),
        ("回到中心(-150,-150)", -150, -150),
    ]
    
    print("开始大幅度移动测试")
    wait_for_user_input("准备开始大移动测试", 3)
    
    for desc, x, y in large_movements:
        print(f"执行: {desc}")
        try:
            ghub_move(x, y)
            time.sleep(1)  # 给用户更多时间观察大移动
        except Exception as e:
            print(f"✗ {desc} 失败: {e}")
            return False
    
    print("✓ 大移动测试完成")
    return True

def test_continuous_movement():
    """测试连续移动"""
    print("\n=== 连续移动测试 ===")
    print("将执行圆形移动模式")
    wait_for_user_input("准备开始圆形移动", 3)
    
    try:
        # 圆形移动
        import math
        radius = 50
        steps = 16
        
        for i in range(steps):
            angle = 2 * math.pi * i / steps
            x = int(radius * math.cos(angle))
            y = int(radius * math.sin(angle))
            
            if i == 0:
                # 第一步移动到起始位置
                ghub_move(x, y)
            else:
                # 计算相对移动
                prev_angle = 2 * math.pi * (i-1) / steps
                prev_x = int(radius * math.cos(prev_angle))
                prev_y = int(radius * math.sin(prev_angle))
                
                dx = x - prev_x
                dy = y - prev_y
                ghub_move(dx, dy)
            
            time.sleep(0.2)
        
        # 回到中心
        ghub_move(-x, -y)
        print("✓ 圆形移动测试完成")
        return True
        
    except Exception as e:
        print(f"✗ 连续移动测试失败: {e}")
        return False

def test_click_functionality():
    """测试点击功能"""
    print("\n=== 点击功能测试 ===")
    print("将测试鼠标点击功能（请确保鼠标指针在安全位置）")
    wait_for_user_input("准备测试点击功能", 5)
    
    try:
        # 测试左键点击
        print("执行左键点击...")
        ghub_click("left")
        time.sleep(0.5)
        
        # 测试右键点击
        print("执行右键点击...")
        ghub_click("right")
        time.sleep(0.5)
        
        print("✓ 点击功能测试完成")
        return True
        
    except Exception as e:
        print(f"✗ 点击功能测试失败: {e}")
        return False

def interactive_test():
    """交互式测试"""
    print("\n=== 交互式测试 ===")
    print("您可以手动输入移动参数进行测试")
    
    while True:
        try:
            user_input = input("\n请输入移动参数 (格式: x,y) 或输入 'q' 退出: ").strip()
            
            if user_input.lower() == 'q':
                break
            
            if ',' in user_input:
                x_str, y_str = user_input.split(',', 1)
                x = int(x_str.strip())
                y = int(y_str.strip())
                
                print(f"执行移动: ghub_move({x}, {y})")
                ghub_move(x, y)
                print("✓ 移动完成")
            else:
                print("格式错误，请使用 'x,y' 格式")
                
        except ValueError:
            print("输入错误，请输入有效的数字")
        except KeyboardInterrupt:
            print("\n用户中断测试")
            break
        except Exception as e:
            print(f"执行错误: {e}")

def main():
    """主测试函数"""
    print("G-Hub真实鼠标移动测试")
    print("=" * 50)
    print(f"测试时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # 初始化设备
    print("\n初始化G-Hub设备...")
    try:
        initialize_mouse()
        print("✓ G-Hub设备连接成功")
    except Exception as e:
        print(f"✗ 无法连接到G-Hub设备: {e}")
        return
    print("\n注意：请确保鼠标指针在屏幕安全区域，避免意外点击")
    
    test_results = []
    
    # 执行各项测试
    tests = [
        ("基本移动测试", test_basic_movements),
        ("精确移动测试", test_precision_movements),
        ("大幅度移动测试", test_large_movements),
        ("连续移动测试", test_continuous_movement),
        ("点击功能测试", test_click_functionality),
    ]
    
    for test_name, test_func in tests:
        print(f"\n{'='*20} {test_name} {'='*20}")
        try:
            result = test_func()
            test_results.append((test_name, result))
            if result:
                print(f"✓ {test_name} 通过")
            else:
                print(f"✗ {test_name} 失败")
        except Exception as e:
            print(f"✗ {test_name} 异常: {e}")
            test_results.append((test_name, False))
        
        time.sleep(1)  # 测试间隔
    
    # 显示测试结果
    print("\n" + "=" * 50)
    print("测试结果总结:")
    passed = 0
    for test_name, result in test_results:
        status = "✓ 通过" if result else "✗ 失败"
        print(f"  {test_name}: {status}")
        if result:
            passed += 1
    
    total = len(test_results)
    print(f"\n总体结果: {passed}/{total} 测试通过 ({passed/total*100:.1f}%)")
    
    # 交互式测试
    if passed > 0:
        user_choice = input("\n是否进行交互式测试? (y/n): ").strip().lower()
        if user_choice == 'y':
            interactive_test()
    
    # 清理
    try:
        MouseMove.mouse_close()
        print("\n设备连接已关闭")
    except:
        pass

if __name__ == "__main__":
    main()