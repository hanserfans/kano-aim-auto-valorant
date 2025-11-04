#!/usr/bin/env python3
"""
测试修复后的激活键检测逻辑
专门检查 main_onnx.py 中的激活键检测是否正常工作
"""

import win32api
import time
import sys

def test_activation_key_logic():
    """测试修复后的激活键检测逻辑"""
    print("=== 测试修复后的激活键检测逻辑 ===")
    print("问题描述: 用户反馈右键按住但系统显示'无激活键按下'")
    print("测试目标: 验证修复后的激活键检测逻辑")
    print()
    
    # 模拟修复后的激活键检测逻辑
    last_activation_time = 0
    activation_timeout = 100  # 100ms 容忍度
    
    print("激活键说明:")
    print("- 右键 (0x02): 瞄准 + 触发")
    print("- Caps Lock (0x14): 仅瞄准")
    print()
    print("修复后的逻辑:")
    print("- 添加了激活键状态缓存")
    print("- 100ms 释放容忍度")
    print("- 连续移动支持")
    print()
    
    print("请按住激活键进行测试...")
    print("按 Ctrl+C 退出")
    print("-" * 50)
    
    test_count = 0
    
    try:
        while True:
            test_count += 1
            current_time = time.time() * 1000  # 转换为毫秒
            
            # 检测激活键状态 (模拟修复后的逻辑)
            caps_lock_pressed = win32api.GetKeyState(0x14) & 0x0001
            right_mouse_pressed = win32api.GetKeyState(0x02) & 0x8000
            
            # 修复后的激活键检测逻辑
            activation_key_pressed = caps_lock_pressed or right_mouse_pressed
            
            # 激活键状态缓存和容忍度检查
            if activation_key_pressed:
                last_activation_time = current_time
                is_activation_valid = True
            else:
                # 检查是否在容忍时间内
                time_since_last = current_time - last_activation_time
                is_activation_valid = time_since_last <= activation_timeout
            
            # 显示检测结果
            status_parts = []
            if caps_lock_pressed:
                status_parts.append("Caps Lock")
            if right_mouse_pressed:
                status_parts.append("右键")
            
            if status_parts:
                status = " + ".join(status_parts) + " 激活"
                valid_status = "✓ 有效" if is_activation_valid else "✗ 无效"
            else:
                if is_activation_valid:
                    time_left = activation_timeout - (current_time - last_activation_time)
                    status = f"无按键 (容忍剩余: {time_left:.0f}ms)"
                    valid_status = "✓ 容忍期内"
                else:
                    status = "无按键"
                    valid_status = "✗ 无激活键"
            
            print(f"[{test_count:3d}] {status:<25} | {valid_status}")
            
            time.sleep(0.1)  # 100ms 间隔
            
    except KeyboardInterrupt:
        print("\n测试结束")
        print(f"总共测试了 {test_count} 次")

def analyze_main_onnx_logic():
    """分析 main_onnx.py 中的激活键逻辑"""
    print("\n=== 分析 main_onnx.py 中的激活键逻辑 ===")
    
    try:
        with open('main_onnx.py', 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 查找激活键相关的代码
        lines = content.split('\n')
        activation_lines = []
        
        for i, line in enumerate(lines, 1):
            if any(keyword in line for keyword in [
                'GetKeyState', 'activation', '激活键', '无激活键按下',
                'caps_lock_pressed', 'right_mouse_pressed'
            ]):
                activation_lines.append((i, line.strip()))
        
        print("找到的激活键相关代码:")
        for line_num, line_content in activation_lines:
            print(f"  行 {line_num:3d}: {line_content}")
        
        # 检查是否包含修复后的逻辑
        has_timeout = 'activation_timeout' in content
        has_cache = 'last_activation_time' in content
        has_valid_check = 'is_activation_valid' in content
        
        print(f"\n修复状态检查:")
        print(f"  激活键超时逻辑: {'✓' if has_timeout else '✗'}")
        print(f"  激活键状态缓存: {'✓' if has_cache else '✗'}")
        print(f"  激活键有效性检查: {'✓' if has_valid_check else '✗'}")
        
        if not all([has_timeout, has_cache, has_valid_check]):
            print("\n⚠️  警告: 修复可能没有正确应用!")
            print("建议重新应用修复或检查 main_onnx.py 文件")
        else:
            print("\n✓ 修复已正确应用")
            
    except FileNotFoundError:
        print("错误: 找不到 main_onnx.py 文件")
    except Exception as e:
        print(f"错误: {e}")

if __name__ == "__main__":
    analyze_main_onnx_logic()
    print()
    test_activation_key_logic()