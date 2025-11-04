#!/usr/bin/env python3
"""
测试G-Hub鼠标上下左右移动精度
专门测试四个方向的移动准确性
"""

import time
import pyautogui
from mouse_driver.MouseMove import ghub_move, initialize_mouse

def test_directional_precision():
    """测试上下左右四个方向的移动精度"""
    print("=== G-Hub鼠标方向移动精度测试 ===\n")
    
    # 初始化鼠标
    if not initialize_mouse():
        print("❌ G-Hub鼠标初始化失败")
        return
    
    print("✅ G-Hub鼠标初始化成功")
    
    # 测试用例：[方向名称, (dx, dy), 描述]
    test_cases = [
        ("右移", (10, 0), "向右移动10像素"),
        ("右移", (20, 0), "向右移动20像素"),
        ("右移", (50, 0), "向右移动50像素"),
        
        ("左移", (-10, 0), "向左移动10像素"),
        ("左移", (-20, 0), "向左移动20像素"),
        ("左移", (-50, 0), "向左移动50像素"),
        
        ("下移", (0, 10), "向下移动10像素"),
        ("下移", (0, 20), "向下移动20像素"),
        ("下移", (0, 50), "向下移动50像素"),
        
        ("上移", (0, -10), "向上移动10像素"),
        ("上移", (0, -20), "向上移动20像素"),
        ("上移", (0, -50), "向上移动50像素"),
    ]
    
    results = []
    
    for i, (direction, (dx, dy), description) in enumerate(test_cases):
        print(f"\n测试 {i+1}: {description}")
        
        # 记录初始位置
        start_pos = pyautogui.position()
        print(f"  初始位置: ({start_pos.x}, {start_pos.y})")
        
        # 等待稳定
        time.sleep(0.3)
        
        # 执行G-Hub移动
        success = ghub_move(dx, dy)
        if not success:
            print("  ❌ 移动失败")
            continue
            
        time.sleep(0.2)
        
        # 记录结束位置
        end_pos = pyautogui.position()
        actual_dx = end_pos.x - start_pos.x
        actual_dy = end_pos.y - start_pos.y
        
        print(f"  结束位置: ({end_pos.x}, {end_pos.y})")
        print(f"  期望移动: ({dx}, {dy})")
        print(f"  实际移动: ({actual_dx}, {actual_dy})")
        
        # 计算误差
        error_x = abs(actual_dx - dx)
        error_y = abs(actual_dy - dy)
        total_error = error_x + error_y
        
        print(f"  误差: X={error_x}, Y={error_y}, 总计={total_error}")
        
        # 计算精度百分比
        if dx != 0:
            accuracy_x = (1 - error_x / abs(dx)) * 100 if abs(dx) > 0 else 100
        else:
            accuracy_x = 100 if error_x == 0 else 0
            
        if dy != 0:
            accuracy_y = (1 - error_y / abs(dy)) * 100 if abs(dy) > 0 else 100
        else:
            accuracy_y = 100 if error_y == 0 else 0
        
        # 评估精度
        if total_error == 0:
            status = "✅ 完美精度"
        elif total_error <= 2:
            status = "✅ 精度良好"
        elif total_error <= 5:
            status = "⚠️ 精度一般"
        else:
            status = "❌ 精度较差"
        
        print(f"  {status}")
        if dx != 0:
            print(f"  X轴精度: {accuracy_x:.1f}%")
        if dy != 0:
            print(f"  Y轴精度: {accuracy_y:.1f}%")
        
        # 保存结果
        results.append({
            'direction': direction,
            'expected': (dx, dy),
            'actual': (actual_dx, actual_dy),
            'error': total_error,
            'accuracy_x': accuracy_x if dx != 0 else None,
            'accuracy_y': accuracy_y if dy != 0 else None,
            'status': status
        })
        
        # 移动鼠标到新位置准备下次测试
        pyautogui.moveTo(start_pos.x + 200, start_pos.y)
        time.sleep(0.3)
    
    # 生成总结报告
    print("\n" + "="*50)
    print("📊 精度测试总结报告")
    print("="*50)
    
    # 按方向分组统计
    directions = {}
    for result in results:
        direction = result['direction']
        if direction not in directions:
            directions[direction] = []
        directions[direction].append(result)
    
    for direction, tests in directions.items():
        print(f"\n🎯 {direction}方向测试结果:")
        total_tests = len(tests)
        perfect_count = sum(1 for t in tests if "完美精度" in t['status'])
        good_count = sum(1 for t in tests if "精度良好" in t['status'])
        
        print(f"  总测试数: {total_tests}")
        print(f"  完美精度: {perfect_count}/{total_tests} ({perfect_count/total_tests*100:.1f}%)")
        print(f"  精度良好: {good_count}/{total_tests} ({good_count/total_tests*100:.1f}%)")
        
        # 计算平均误差
        avg_error = sum(t['error'] for t in tests) / total_tests
        print(f"  平均误差: {avg_error:.1f}像素")
        
        # 计算平均精度
        if direction in ["右移", "左移"]:
            accuracies = [t['accuracy_x'] for t in tests if t['accuracy_x'] is not None]
        else:
            accuracies = [t['accuracy_y'] for t in tests if t['accuracy_y'] is not None]
        
        if accuracies:
            avg_accuracy = sum(accuracies) / len(accuracies)
            print(f"  平均精度: {avg_accuracy:.1f}%")
    
    # 整体评估
    total_tests = len(results)
    perfect_total = sum(1 for r in results if "完美精度" in r['status'])
    good_total = sum(1 for r in results if "精度良好" in r['status'])
    
    print(f"\n🏆 整体评估:")
    print(f"  总体精度: {(perfect_total + good_total)/total_tests*100:.1f}%")
    print(f"  完美精度率: {perfect_total/total_tests*100:.1f}%")
    
    if (perfect_total + good_total) / total_tests >= 0.8:
        print("  ✅ 校正因子效果良好，适合实际使用")
    elif (perfect_total + good_total) / total_tests >= 0.6:
        print("  ⚠️ 校正因子基本可用，建议微调")
    else:
        print("  ❌ 校正因子需要重新调整")

if __name__ == "__main__":
    print("请确保：")
    print("1. G-Hub软件已运行")
    print("2. DPI设置为1600")
    print("3. 当前校正因子为0.62")
    print("\n按Enter开始测试...")
    input()
    
    test_directional_precision()