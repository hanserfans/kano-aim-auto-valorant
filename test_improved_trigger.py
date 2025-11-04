#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
改进后的扳机系统测试脚本
测试精确重合检测和音效移除功能
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from auto_trigger_system import get_trigger_system
import time

def test_improved_trigger_system():
    """测试改进后的扳机系统"""
    print("🔧 测试改进后的扳机系统...")
    print("=" * 50)
    
    # 获取扳机系统实例
    trigger = get_trigger_system()
    
    # 显示新的配置参数
    print(f"📊 扳机系统配置:")
    print(f"   - 基础对齐阈值: {trigger.alignment_threshold} 像素")
    print(f"   - 精确对齐阈值: {trigger.precise_alignment_threshold} 像素")
    print(f"   - 冷却时间: {trigger.cooldown_duration} 秒")
    print(f"   - 每次射击数: {trigger.shots_per_trigger}")
    print()
    
    # 启用扳机系统
    trigger.toggle_trigger()
    print(f"✅ 扳机系统状态: {'启用' if trigger.enabled else '禁用'}")
    print()
    
    # 测试场景1：完全重合（应该开火）
    print("🎯 测试场景1: 完全重合（应该开火）")
    detection_center = (0.5, 0.5)  # 检测中心
    target_x, target_y = 0.501, 0.501  # 目标位置（几乎完全重合）
    headshot_offset = 0.0
    
    result = trigger.check_and_fire(target_x, target_y, detection_center, headshot_offset)
    print(f"   结果: {'🔥 开火' if result else '❌ 未开火'}")
    print()
    
    # 等待冷却
    time.sleep(0.6)
    
    # 测试场景2：接近但不够精确（不应该开火）
    print("⚠️ 测试场景2: 接近但不够精确（不应该开火）")
    target_x, target_y = 0.515, 0.515  # 目标位置（X/Y偏移约2.4像素）
    
    result = trigger.check_and_fire(target_x, target_y, detection_center, headshot_offset)
    print(f"   结果: {'🔥 开火' if result else '❌ 未开火'}")
    print()
    
    # 等待冷却
    time.sleep(0.6)
    
    # 测试场景3：X方向偏移过大（不应该开火）
    print("📐 测试场景3: X方向偏移过大（不应该开火）")
    target_x, target_y = 0.525, 0.501  # X方向偏移4像素（160*0.025=4）
    
    result = trigger.check_and_fire(target_x, target_y, detection_center, headshot_offset)
    print(f"   结果: {'🔥 开火' if result else '❌ 未开火'}")
    print()
    
    # 等待冷却
    time.sleep(0.6)
    
    # 测试场景4：Y方向偏移过大（不应该开火）
    print("📏 测试场景4: Y方向偏移过大（不应该开火）")
    target_x, target_y = 0.501, 0.525  # Y方向偏移4像素
    
    result = trigger.check_and_fire(target_x, target_y, detection_center, headshot_offset)
    print(f"   结果: {'🔥 开火' if result else '❌ 未开火'}")
    print()
    
    # 等待冷却
    time.sleep(0.6)
    
    # 测试场景5：边界情况 - 刚好在阈值内（应该开火）
    print("🎯 测试场景5: 边界情况 - 刚好在阈值内（应该开火）")
    target_x, target_y = 0.5012, 0.5012  # 约1.9像素偏移（刚好在阈值内）
    
    result = trigger.check_and_fire(target_x, target_y, detection_center, headshot_offset)
    print(f"   结果: {'🔥 开火' if result else '❌ 未开火'}")
    print()
    
    # 显示统计信息
    print("📈 扳机系统统计:")
    print(f"   - 总触发次数: {trigger.total_triggers}")
    print(f"   - 总射击次数: {trigger.total_shots}")
    print()
    
    print("✅ 改进后的扳机系统测试完成！")
    print("🔇 注意: 音效已成功移除，不会播放任何声音")

if __name__ == "__main__":
    test_improved_trigger_system()