"""
硬件信号测试工具
测试每次开火是否正确发送多个硬件信号
"""

import time
import sys
from typing import List, Dict

def test_arduino_multiple_clicks():
    """测试Arduino驱动的多次点击"""
    print("🔧 测试Arduino驱动多次点击")
    print("=" * 50)
    
    try:
        from arduino_mouse_driver import ArduinoMouseDriver
        
        driver = ArduinoMouseDriver()
        
        if not driver.is_arduino_connected:
            print("❌ Arduino未连接，跳过测试")
            return False
        
        print("✅ Arduino连接成功")
        
        # 测试连续点击
        shots = 3
        interval = 0.1  # 100ms间隔
        
        print(f"🎯 测试连续点击 {shots} 次，间隔 {interval}s")
        
        results = []
        for i in range(shots):
            print(f"   🔥 发送第 {i+1} 次点击信号...")
            
            start_time = time.time()
            result = driver.click_mouse('L')
            end_time = time.time()
            
            results.append({
                'shot': i+1,
                'success': result['success'],
                'method': result['method'],
                'duration': end_time - start_time,
                'response': result.get('response', 'N/A')
            })
            
            if result['success']:
                print(f"   ✅ 第 {i+1} 次点击成功 ({result['method']}) - 耗时: {end_time - start_time:.3f}s")
            else:
                print(f"   ❌ 第 {i+1} 次点击失败: {result.get('error', 'Unknown')}")
            
            if i < shots - 1:
                time.sleep(interval)
        
        driver.close()
        
        # 分析结果
        successful_shots = sum(1 for r in results if r['success'])
        print(f"\n📊 测试结果:")
        print(f"   • 总共发送: {shots} 次信号")
        print(f"   • 成功发送: {successful_shots} 次")
        print(f"   • 成功率: {successful_shots/shots*100:.1f}%")
        
        return successful_shots == shots
        
    except Exception as e:
        print(f"❌ Arduino测试失败: {e}")
        return False

def test_ghub_multiple_clicks():
    """测试G-Hub驱动的多次点击"""
    print("\n🔧 测试G-Hub驱动多次点击")
    print("=" * 50)
    
    try:
        from mouse_driver.MouseMove import ghub_click
        
        shots = 3
        interval = 0.1
        
        print(f"🎯 测试G-Hub连续点击 {shots} 次，间隔 {interval}s")
        print("⚠️ 注意：这将实际执行点击操作！")
        
        # 给用户5秒准备时间
        for i in range(5, 0, -1):
            print(f"   倒计时: {i}s...")
            time.sleep(1)
        
        results = []
        for i in range(shots):
            print(f"   🔥 发送第 {i+1} 次G-Hub点击...")
            
            start_time = time.time()
            try:
                ghub_click("left")
                end_time = time.time()
                
                results.append({
                    'shot': i+1,
                    'success': True,
                    'duration': end_time - start_time
                })
                
                print(f"   ✅ 第 {i+1} 次G-Hub点击完成 - 耗时: {end_time - start_time:.3f}s")
                
            except Exception as e:
                end_time = time.time()
                results.append({
                    'shot': i+1,
                    'success': False,
                    'error': str(e),
                    'duration': end_time - start_time
                })
                print(f"   ❌ 第 {i+1} 次G-Hub点击失败: {e}")
            
            if i < shots - 1:
                time.sleep(interval)
        
        successful_shots = sum(1 for r in results if r['success'])
        print(f"\n📊 G-Hub测试结果:")
        print(f"   • 总共发送: {shots} 次信号")
        print(f"   • 成功发送: {successful_shots} 次")
        print(f"   • 成功率: {successful_shots/shots*100:.1f}%")
        
        return successful_shots == shots
        
    except ImportError:
        print("❌ G-Hub驱动不可用")
        return False
    except Exception as e:
        print(f"❌ G-Hub测试失败: {e}")
        return False

def test_winapi_multiple_clicks():
    """测试Win32 API的多次点击"""
    print("\n🔧 测试Win32 API多次点击")
    print("=" * 50)
    
    try:
        import win32api
        import win32con
        
        shots = 3
        interval = 0.1
        
        print(f"🎯 测试Win32 API连续点击 {shots} 次，间隔 {interval}s")
        print("⚠️ 注意：这将实际执行点击操作！")
        
        # 给用户5秒准备时间
        for i in range(5, 0, -1):
            print(f"   倒计时: {i}s...")
            time.sleep(1)
        
        results = []
        for i in range(shots):
            print(f"   🔥 发送第 {i+1} 次Win32点击...")
            
            start_time = time.time()
            try:
                win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
                time.sleep(0.01)
                win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
                end_time = time.time()
                
                results.append({
                    'shot': i+1,
                    'success': True,
                    'duration': end_time - start_time
                })
                
                print(f"   ✅ 第 {i+1} 次Win32点击完成 - 耗时: {end_time - start_time:.3f}s")
                
            except Exception as e:
                end_time = time.time()
                results.append({
                    'shot': i+1,
                    'success': False,
                    'error': str(e),
                    'duration': end_time - start_time
                })
                print(f"   ❌ 第 {i+1} 次Win32点击失败: {e}")
            
            if i < shots - 1:
                time.sleep(interval)
        
        successful_shots = sum(1 for r in results if r['success'])
        print(f"\n📊 Win32 API测试结果:")
        print(f"   • 总共发送: {shots} 次信号")
        print(f"   • 成功发送: {successful_shots} 次")
        print(f"   • 成功率: {successful_shots/shots*100:.1f}%")
        
        return successful_shots == shots
        
    except Exception as e:
        print(f"❌ Win32 API测试失败: {e}")
        return False

def test_trigger_system_fire():
    """测试扳机系统的开火逻辑"""
    print("\n🔧 测试扳机系统开火逻辑")
    print("=" * 50)
    
    try:
        from auto_trigger_system import get_trigger_system
        
        trigger_system = get_trigger_system()
        
        print(f"📋 扳机系统配置:")
        print(f"   • 连发数量: {trigger_system.shots_per_trigger}")
        print(f"   • 连发间隔: {trigger_system.shot_interval}s")
        print(f"   • 冷却时间: {trigger_system.cooldown_duration}s")
        
        # 检查是否在冷却中
        if trigger_system.is_on_cooldown():
            remaining = trigger_system.cooldown_duration - (time.time() - trigger_system.last_fire_time)
            print(f"⚠️ 当前在冷却中，剩余 {remaining:.1f}s")
            print("等待冷却结束...")
            time.sleep(remaining + 0.1)
        
        print("🎯 模拟扳机系统开火（不实际点击）")
        
        # 模拟开火逻辑
        shots_per_trigger = trigger_system.shots_per_trigger
        shot_interval = trigger_system.shot_interval
        
        print(f"开始模拟连发 {shots_per_trigger} 发...")
        
        for i in range(shots_per_trigger):
            print(f"   🔥 模拟第 {i+1} 发开火")
            
            # 这里不实际点击，只是模拟逻辑
            if i < shots_per_trigger - 1:
                print(f"   ⏱️ 等待连发间隔 {shot_interval}s")
                time.sleep(shot_interval)
        
        print(f"✅ 模拟开火完成，共 {shots_per_trigger} 发")
        
        return True
        
    except Exception as e:
        print(f"❌ 扳机系统测试失败: {e}")
        return False

def analyze_potential_issues():
    """分析潜在问题"""
    print("\n🔍 潜在问题分析")
    print("=" * 50)
    
    issues = []
    
    # 检查配置一致性
    try:
        from config import autoFireShots
        from auto_trigger_system import get_trigger_system
        
        trigger_system = get_trigger_system()
        
        if autoFireShots != trigger_system.shots_per_trigger:
            issues.append(f"配置不一致: config.py({autoFireShots}) vs trigger_system({trigger_system.shots_per_trigger})")
        
        if trigger_system.shot_interval > 0.5:
            issues.append(f"连发间隔过长: {trigger_system.shot_interval}s，可能影响连发效果")
        
        if trigger_system.cooldown_duration < 0.1:
            issues.append(f"冷却时间过短: {trigger_system.cooldown_duration}s，可能导致重复触发")
            
    except Exception as e:
        issues.append(f"配置检查失败: {e}")
    
    # 检查硬件驱动
    try:
        from arduino_mouse_driver import ArduinoMouseDriver
        driver = ArduinoMouseDriver()
        if not driver.is_arduino_connected:
            issues.append("Arduino驱动未连接，将使用备用方案")
        driver.close()
    except:
        issues.append("Arduino驱动不可用")
    
    if issues:
        print("🚨 发现的问题:")
        for i, issue in enumerate(issues, 1):
            print(f"   {i}. {issue}")
    else:
        print("✅ 未发现明显问题")
    
    print("\n💡 建议:")
    print("   1. 确保配置文件中的开火数设置一致")
    print("   2. 检查硬件驱动连接状态")
    print("   3. 适当调整连发间隔和冷却时间")
    print("   4. 在游戏中实际测试开火效果")

def main():
    print("🔫 硬件信号测试工具")
    print("=" * 60)
    print("测试每次开火是否正确发送多个硬件信号")
    print("=" * 60)
    
    # 分析潜在问题
    analyze_potential_issues()
    
    # 测试扳机系统逻辑
    test_trigger_system_fire()
    
    # 测试Arduino驱动
    arduino_ok = test_arduino_multiple_clicks()
    
    print("\n" + "=" * 60)
    print("📋 测试总结:")
    print(f"   • Arduino驱动: {'✅ 正常' if arduino_ok else '❌ 异常'}")
    
    print("\n💡 如果问题仍然存在，可能的原因:")
    print("   1. 游戏内部限制了连发速度")
    print("   2. 硬件信号被游戏过滤")
    print("   3. 扳机系统被其他逻辑中断")
    print("   4. 配置文件设置不正确")
    
    print("\n🔧 建议解决方案:")
    print("   1. 检查游戏内设置")
    print("   2. 调整连发间隔时间")
    print("   3. 确认扳机系统配置")
    print("   4. 在游戏中实际测试")

if __name__ == "__main__":
    main()