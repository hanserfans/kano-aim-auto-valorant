#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
开火时停止移动功能测试脚本
测试扳机系统在开火时是否能正确暂停和恢复鼠标移动
"""

import time
import sys
import os

# 添加项目根目录到路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from auto_trigger_system import get_trigger_system

def test_movement_stop_functionality():
    """测试开火时停止移动的功能"""
    print("="*60)
    print("🧪 开火时停止移动功能测试")
    print("="*60)
    
    # 初始化扳机系统
    trigger_system = get_trigger_system()
    
    # 启用扳机系统进行测试
    trigger_system.enabled = True
    
    print(f"[INFO] 扳机系统初始化完成")
    print(f"[INFO] 扳机状态: {'启用' if trigger_system.enabled else '禁用'}")
    print(f"[INFO] 对齐阈值: {trigger_system.alignment_threshold}像素")
    print(f"[INFO] 精确对齐阈值: {trigger_system.precise_alignment_threshold}像素")
    print(f"[INFO] 连发数量: {trigger_system.shots_per_trigger}发")
    print(f"[INFO] 冷却时间: {trigger_system.cooldown_duration}秒")
    
    # 模拟移动控制状态
    movement_paused = False
    movement_events = []
    
    def pause_movement():
        """模拟暂停鼠标移动"""
        nonlocal movement_paused
        movement_paused = True
        movement_events.append(("pause", time.time()))
        print("[TEST] ⏸️ 模拟鼠标移动已暂停")
    
    def resume_movement():
        """模拟恢复鼠标移动"""
        nonlocal movement_paused
        movement_paused = False
        movement_events.append(("resume", time.time()))
        print("[TEST] ▶️ 模拟鼠标移动已恢复")
    
    # 设置移动控制回调
    trigger_system.set_movement_callbacks(pause_movement, resume_movement)
    print("[INFO] 移动控制回调已设置")
    
    # 测试场景
    test_scenarios = [
        {
            "name": "完美对齐 - 应该触发开火并停止移动",
            "crosshair_x": 0.5,
            "crosshair_y": 0.5,
            "target_x": 0.5001,  # 0.16像素偏移
            "target_y": 0.5001,
            "expected_fire": True
        },
        {
            "name": "精确对齐边界 - 应该触发开火并停止移动",
            "crosshair_x": 0.5,
            "crosshair_y": 0.5,
            "target_x": 0.5006,  # 约0.96像素偏移
            "target_y": 0.5006,
            "expected_fire": True
        },
        {
            "name": "超出精确阈值 - 不应该触发开火",
            "crosshair_x": 0.5,
            "crosshair_y": 0.5,
            "target_x": 0.515,   # 约24像素偏移
            "target_y": 0.515,
            "expected_fire": False
        }
    ]
    
    print("\n" + "="*60)
    print("🎯 开始测试场景")
    print("="*60)
    
    for i, scenario in enumerate(test_scenarios, 1):
        print(f"\n📋 测试场景 {i}: {scenario['name']}")
        print(f"   准星位置: ({scenario['crosshair_x']:.4f}, {scenario['crosshair_y']:.4f})")
        print(f"   目标位置: ({scenario['target_x']:.4f}, {scenario['target_y']:.4f})")
        
        # 重置状态
        movement_events.clear()
        movement_paused = False
        trigger_system.last_fire_time = 0  # 重置冷却
        
        # 执行测试
        start_time = time.time()
        # detection_center 表示检测图像的中心点（归一化坐标）
        detection_center = (scenario['crosshair_x'], scenario['crosshair_y'])
        fired = trigger_system.check_and_fire(
            scenario['target_x'], scenario['target_y'],
            detection_center,
            0.0  # headshot_offset
        )
        end_time = time.time()
        
        # 验证结果
        print(f"   🔫 开火结果: {'是' if fired else '否'}")
        print(f"   ⏱️  执行时间: {(end_time - start_time)*1000:.1f}ms")
        print(f"   📊 移动事件: {len(movement_events)}个")
        
        # 检查移动事件
        if movement_events:
            for event_type, event_time in movement_events:
                relative_time = (event_time - start_time) * 1000
                print(f"      - {event_type}: {relative_time:.1f}ms")
        
        # 验证预期结果
        if fired == scenario['expected_fire']:
            print(f"   ✅ 测试通过: 开火结果符合预期")
        else:
            print(f"   ❌ 测试失败: 预期开火={scenario['expected_fire']}, 实际开火={fired}")
        
        # 验证移动控制
        if fired:
            if len(movement_events) >= 2:
                pause_event = next((e for e in movement_events if e[0] == "pause"), None)
                resume_event = next((e for e in movement_events if e[0] == "resume"), None)
                
                if pause_event and resume_event:
                    print(f"   ✅ 移动控制正常: 暂停 -> 恢复")
                else:
                    print(f"   ❌ 移动控制异常: 缺少暂停或恢复事件")
            else:
                print(f"   ❌ 移动控制异常: 移动事件数量不足")
        else:
            if len(movement_events) == 0:
                print(f"   ✅ 移动控制正常: 未开火时无移动控制事件")
            else:
                print(f"   ❌ 移动控制异常: 未开火但有移动控制事件")
        
        # 等待一段时间以避免冷却影响
        time.sleep(0.6)
    
    print("\n" + "="*60)
    print("📊 测试总结")
    print("="*60)
    print(f"总测试场景: {len(test_scenarios)}个")
    print(f"扳机系统状态: {'正常' if trigger_system.enabled else '禁用'}")
    print(f"总触发次数: {trigger_system.total_triggers}")
    print(f"总射击次数: {trigger_system.total_shots}")
    
    # 检查是否正在开火
    if hasattr(trigger_system, 'is_currently_firing'):
        print(f"当前开火状态: {'是' if trigger_system.is_currently_firing() else '否'}")
    
    print("\n🎉 开火时停止移动功能测试完成！")

if __name__ == "__main__":
    try:
        test_movement_stop_functionality()
    except Exception as e:
        print(f"\n❌ 测试过程中发生错误: {e}")
        import traceback
        traceback.print_exc()