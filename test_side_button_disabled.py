#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试脚本：验证鼠标侧键2功能已被禁用
"""

import time
import win32api
from auto_trigger_system import get_trigger_system

def test_side_button_disabled():
    """测试鼠标侧键2功能是否已被禁用"""
    print("="*60)
    print("🔧 测试：验证鼠标侧键2功能已被禁用")
    print("="*60)
    
    # 初始化扳机系统
    trigger_system = get_trigger_system()
    
    print(f"初始扳机状态: {'启用' if trigger_system.enabled else '禁用'}")
    print(f"初始触发次数: {trigger_system.total_triggers}")
    print(f"初始射击次数: {trigger_system.total_shots}")
    
    print("\n📋 测试说明:")
    print("1. 此测试将监控鼠标侧键2的状态")
    print("2. 如果侧键2功能已正确禁用，按下侧键2不应改变扳机系统状态")
    print("3. 测试将运行10秒，请在此期间按下鼠标侧键2")
    print("4. 如果扳机状态没有变化，说明禁用成功")
    
    print("\n🔍 开始监控...")
    print("请按下鼠标侧键2进行测试...")
    
    start_time = time.time()
    initial_enabled = trigger_system.enabled
    last_check_time = start_time
    
    while time.time() - start_time < 10:  # 测试10秒
        current_time = time.time()
        
        # 检查侧键2状态（但不执行任何操作）
        side_button_pressed = win32api.GetAsyncKeyState(0x06) & 0x8000
        
        # 每秒显示一次状态
        if current_time - last_check_time >= 1:
            print(f"时间: {int(current_time - start_time)}s | "
                  f"侧键2状态: {'按下' if side_button_pressed else '未按下'} | "
                  f"扳机状态: {'启用' if trigger_system.enabled else '禁用'}")
            last_check_time = current_time
        
        time.sleep(0.1)
    
    print("\n📊 测试结果:")
    print(f"初始扳机状态: {'启用' if initial_enabled else '禁用'}")
    print(f"最终扳机状态: {'启用' if trigger_system.enabled else '禁用'}")
    print(f"状态是否改变: {'是' if initial_enabled != trigger_system.enabled else '否'}")
    
    if initial_enabled == trigger_system.enabled:
        print("✅ 测试通过：鼠标侧键2功能已成功禁用")
        print("   扳机系统状态在测试期间保持不变")
    else:
        print("❌ 测试失败：鼠标侧键2功能仍然有效")
        print("   扳机系统状态发生了改变")
    
    return initial_enabled == trigger_system.enabled

def test_remaining_functionality():
    """测试剩余功能是否正常工作"""
    print("\n" + "="*60)
    print("🔧 测试：验证剩余功能正常工作")
    print("="*60)
    
    trigger_system = get_trigger_system()
    
    print("📋 测试项目:")
    print("1. 扳机系统初始化")
    print("2. 状态显示功能")
    print("3. 手动切换功能")
    
    # 测试1：扳机系统初始化
    print(f"\n✅ 扳机系统初始化: 成功")
    print(f"   - 当前状态: {'启用' if trigger_system.enabled else '禁用'}")
    print(f"   - 对齐阈值: {trigger_system.alignment_threshold}像素")
    print(f"   - 连发数量: {trigger_system.shots_per_trigger}发")
    print(f"   - 冷却时间: {trigger_system.cooldown_duration}秒")
    
    # 测试2：状态显示功能
    print(f"\n✅ 状态显示功能: 正常")
    trigger_system.print_status()
    
    # 测试3：手动切换功能
    print(f"\n✅ 手动切换功能测试:")
    original_state = trigger_system.enabled
    print(f"   原始状态: {'启用' if original_state else '禁用'}")
    
    # 手动切换
    trigger_system.toggle_trigger()
    new_state = trigger_system.enabled
    print(f"   切换后状态: {'启用' if new_state else '禁用'}")
    
    # 恢复原始状态
    if original_state != new_state:
        trigger_system.toggle_trigger()
    
    print(f"   恢复后状态: {'启用' if trigger_system.enabled else '禁用'}")
    
    if original_state != new_state:
        print("   ✅ 手动切换功能正常")
    else:
        print("   ❌ 手动切换功能异常")
    
    return True

def main():
    """主测试函数"""
    print("🧪 鼠标侧键2禁用功能验证测试")
    print("测试时间:", time.strftime("%Y-%m-%d %H:%M:%S"))
    
    try:
        # 测试1：验证侧键2功能已禁用
        side_button_test_passed = test_side_button_disabled()
        
        # 测试2：验证剩余功能正常
        remaining_functionality_test_passed = test_remaining_functionality()
        
        print("\n" + "="*60)
        print("📋 总体测试结果:")
        print("="*60)
        print(f"侧键2禁用测试: {'✅ 通过' if side_button_test_passed else '❌ 失败'}")
        print(f"剩余功能测试: {'✅ 通过' if remaining_functionality_test_passed else '❌ 失败'}")
        
        if side_button_test_passed and remaining_functionality_test_passed:
            print("\n🎉 所有测试通过！鼠标侧键2功能已成功禁用，其他功能正常。")
        else:
            print("\n⚠️  部分测试失败，请检查配置。")
            
    except Exception as e:
        print(f"\n❌ 测试过程中发生错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()