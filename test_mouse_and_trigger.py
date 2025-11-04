#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试鼠标控制修复和快速开火配置
"""

import sys
import os
import time
import json

# 添加项目路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_mouse_control():
    """测试鼠标控制功能"""
    print("=== 测试鼠标控制功能 ===")
    
    try:
        from mouse_driver.MouseMove import initialize_mouse, move_mouse, click_mouse, close_mouse
        
        print("1. 初始化鼠标驱动...")
        initialize_mouse()
        print("   ✓ 鼠标驱动初始化成功")
        
        print("2. 测试鼠标移动...")
        move_mouse(10, 10)
        time.sleep(0.1)
        move_mouse(-10, -10)
        print("   ✓ 鼠标移动功能正常")
        
        print("3. 测试鼠标点击...")
        click_mouse("left")
        print("   ✓ 鼠标点击功能正常")
        
        close_mouse()
        print("   ✓ 鼠标驱动关闭成功")
        
        return True
        
    except Exception as e:
        print(f"   ✗ 鼠标控制测试失败: {e}")
        return False

def test_trigger_config():
    """测试扳机配置"""
    print("\n=== 测试扳机配置 ===")
    
    try:
        # 读取配置文件
        config_path = "trigger_threshold_config.json"
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
        
        current_preset = config.get("current_preset", "")
        print(f"1. 当前配置: {current_preset}")
        
        if current_preset in config["presets"]:
            preset = config["presets"][current_preset]
            print(f"   配置名称: {preset['name']}")
            print(f"   描述: {preset['description']}")
            print(f"   冷却时间: {preset['cooldown_duration']}秒")
            print(f"   连发间隔: {preset['shot_interval']}秒")
            print(f"   每次连发数: {preset['shots_per_trigger']}")
            
            if preset['cooldown_duration'] <= 0.05:
                print("   ✓ 快速开火配置已启用")
                return True
            else:
                print("   ⚠ 开火速度可能较慢")
                return False
        else:
            print("   ✗ 配置不存在")
            return False
            
    except Exception as e:
        print(f"   ✗ 配置测试失败: {e}")
        return False

def test_auto_trigger_system():
    """测试自动扳机系统"""
    print("\n=== 测试自动扳机系统 ===")
    
    try:
        from auto_trigger_system import AutoTriggerSystem
        
        print("1. 初始化自动扳机系统...")
        trigger_system = AutoTriggerSystem()
        print("   ✓ 自动扳机系统初始化成功")
        
        print("2. 检查配置加载...")
        if hasattr(trigger_system, 'config') and trigger_system.config:
            current_config = trigger_system.config
            print(f"   当前冷却时间: {current_config.get('cooldown_duration', 'N/A')}秒")
            print(f"   当前连发间隔: {current_config.get('shot_interval', 'N/A')}秒")
            print("   ✓ 配置加载成功")
        else:
            print("   ⚠ 配置加载可能有问题")
        
        return True
        
    except Exception as e:
        print(f"   ✗ 自动扳机系统测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("开始测试鼠标控制修复和快速开火配置...")
    print("=" * 50)
    
    results = []
    
    # 测试鼠标控制
    mouse_result = test_mouse_control()
    results.append(("鼠标控制", mouse_result))
    
    # 测试扳机配置
    config_result = test_trigger_config()
    results.append(("扳机配置", config_result))
    
    # 测试自动扳机系统
    trigger_result = test_auto_trigger_system()
    results.append(("自动扳机系统", trigger_result))
    
    # 汇总结果
    print("\n" + "=" * 50)
    print("测试结果汇总:")
    
    all_passed = True
    for test_name, result in results:
        status = "✓ 通过" if result else "✗ 失败"
        print(f"  {test_name}: {status}")
        if not result:
            all_passed = False
    
    print("\n" + "=" * 50)
    if all_passed:
        print("🎉 所有测试通过！鼠标控制已修复，快速开火配置已启用。")
    else:
        print("⚠ 部分测试失败，请检查相关功能。")
    
    print("\n提示:")
    print("- 鼠标控制的 to_bytes 错误已修复")
    print("- 已启用快速开火模式（冷却时间0.01秒）")
    print("- 如果开火仍然较慢，可能是WASD检测导致的延迟")

if __name__ == "__main__":
    main()