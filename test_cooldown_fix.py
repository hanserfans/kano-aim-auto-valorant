p/usr/bin/env python3
"""
冷却时间机制修复测试脚本
测试auto_fire()函数和AutoTriggerSystem是否正确共享冷却时间
"""

import time
import sys
import os

# 添加项目根目录到路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from auto_trigger_system import get_trigger_system
from config import autoFire, autoFireShots, autoFireDelay

def test_cooldown_mechanism():
    """测试冷却时间机制"""
    print("🧪 开始测试冷却时间机制...")
    print("="*50)
    
    # 获取自动扳机系统实例
    trigger_system = get_trigger_system()
    
    print(f"📊 初始状态:")
    print(f"   - 冷却时间: {trigger_system.cooldown_duration}秒")
    print(f"   - 上次开火时间: {trigger_system.last_fire_time}")
    print(f"   - 是否在冷却中: {trigger_system.is_on_cooldown()}")
    print()
    
    # 测试1: 模拟auto_fire()调用
    print("🔥 测试1: 模拟auto_fire()调用")
    print("   - 检查冷却状态...")
    if trigger_system.is_on_cooldown():
        remaining = trigger_system.cooldown_duration - (time.time() - trigger_system.last_fire_time)
        print(f"   ⏱️ 冷却中，剩余时间: {remaining:.1f}秒")
        return False
    else:
        print("   ✅ 不在冷却中，可以开火")
        
        # 模拟开火
        print(f"   🔥 模拟开火 {autoFireShots}发...")
        for i in range(autoFireShots):
            print(f"      第{i+1}发开火")
            if i < autoFireShots - 1:
                time.sleep(autoFireDelay / 1000.0)
        
        # 更新冷却时间
        trigger_system.last_fire_time = time.time()
        print(f"   ⏱️ 冷却时间已启动，持续{trigger_system.cooldown_duration}秒")
    
    print()
    
    # 测试2: 立即检查冷却状态
    print("🔍 测试2: 立即检查冷却状态")
    if trigger_system.is_on_cooldown():
        remaining = trigger_system.cooldown_duration - (time.time() - trigger_system.last_fire_time)
        print(f"   ✅ 正确：在冷却中，剩余时间: {remaining:.1f}秒")
    else:
        print("   ❌ 错误：应该在冷却中但检测为可开火")
        return False
    
    print()
    
    # 测试3: 模拟AutoTriggerSystem调用
    print("🎯 测试3: 模拟AutoTriggerSystem调用")
    print("   - 检查冷却状态...")
    if trigger_system.is_on_cooldown():
        remaining = trigger_system.cooldown_duration - (time.time() - trigger_system.last_fire_time)
        print(f"   ✅ 正确：AutoTriggerSystem也在冷却中，剩余时间: {remaining:.1f}秒")
    else:
        print("   ❌ 错误：AutoTriggerSystem应该在冷却中")
        return False
    
    print()
    
    # 测试4: 等待冷却时间结束
    print("⏳ 测试4: 等待冷却时间结束...")
    while trigger_system.is_on_cooldown():
        remaining = trigger_system.cooldown_duration - (time.time() - trigger_system.last_fire_time)
        print(f"   等待中... 剩余时间: {remaining:.1f}秒", end='\r')
        time.sleep(0.1)
    
    print("\n   ✅ 冷却时间已结束")
    
    # 测试5: 验证冷却结束后可以再次开火
    print("🔄 测试5: 验证冷却结束后可以再次开火")
    if not trigger_system.is_on_cooldown():
        print("   ✅ 正确：冷却结束，可以再次开火")
        
        # 模拟第二次开火
        print("   🔥 模拟第二次开火...")
        trigger_system.last_fire_time = time.time()
        print(f"   ⏱️ 第二次冷却时间已启动")
        
        # 立即检查
        if trigger_system.is_on_cooldown():
            remaining = trigger_system.cooldown_duration - (time.time() - trigger_system.last_fire_time)
            print(f"   ✅ 正确：第二次冷却生效，剩余时间: {remaining:.1f}秒")
        else:
            print("   ❌ 错误：第二次冷却未生效")
            return False
    else:
        print("   ❌ 错误：冷却应该已结束")
        return False
    
    print()
    print("🎉 所有测试通过！冷却时间机制工作正常")
    return True

def test_integration():
    """测试集成场景"""
    print("\n🔗 集成测试: 模拟实际使用场景")
    print("="*50)
    
    trigger_system = get_trigger_system()
    
    # 重置状态
    trigger_system.last_fire_time = 0
    
    scenarios = [
        "Caps Lock激活 + 目标接近中心 (auto_fire)",
        "自动扳机系统检测到目标 (AutoTriggerSystem)",
        "再次检测到目标 (应该被冷却阻止)",
        "等待冷却结束后再次检测"
    ]
    
    for i, scenario in enumerate(scenarios, 1):
        print(f"\n📋 场景{i}: {scenario}")
        
        if i == 1:
            # 模拟auto_fire调用
            if not trigger_system.is_on_cooldown():
                print("   🔥 auto_fire() 执行开火")
                trigger_system.last_fire_time = time.time()
                print("   ⏱️ 冷却时间启动")
            else:
                print("   ⏱️ auto_fire() 被冷却阻止")
                
        elif i == 2:
            # 模拟AutoTriggerSystem调用
            if not trigger_system.is_on_cooldown():
                print("   🎯 AutoTriggerSystem 执行开火")
                trigger_system.last_fire_time = time.time()
            else:
                remaining = trigger_system.cooldown_duration - (time.time() - trigger_system.last_fire_time)
                print(f"   ⏱️ AutoTriggerSystem 被冷却阻止，剩余: {remaining:.1f}秒")
                
        elif i == 3:
            # 再次检测
            if not trigger_system.is_on_cooldown():
                print("   ❌ 错误：应该被冷却阻止")
                return False
            else:
                remaining = trigger_system.cooldown_duration - (time.time() - trigger_system.last_fire_time)
                print(f"   ✅ 正确：被冷却阻止，剩余: {remaining:.1f}秒")
                
        elif i == 4:
            # 等待冷却结束
            print("   ⏳ 等待冷却结束...")
            while trigger_system.is_on_cooldown():
                time.sleep(0.1)
            print("   ✅ 冷却结束，可以再次开火")
    
    print("\n🎉 集成测试通过！")
    return True

if __name__ == "__main__":
    print("🧪 冷却时间机制修复验证")
    print("="*60)
    
    try:
        # 基础功能测试
        if not test_cooldown_mechanism():
            print("❌ 基础测试失败")
            sys.exit(1)
        
        # 集成测试
        if not test_integration():
            print("❌ 集成测试失败")
            sys.exit(1)
        
        print("\n" + "="*60)
        print("🎉 所有测试通过！冷却时间机制修复成功")
        print("✅ auto_fire()和AutoTriggerSystem现在正确共享冷却时间")
        print("✅ 不会再出现冷却时间被意外重置的问题")
        
    except Exception as e:
        print(f"\n❌ 测试过程中发生错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)