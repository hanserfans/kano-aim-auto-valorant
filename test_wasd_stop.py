"""
测试开火时停止WASD键移动功能
验证扳机系统是否能正确控制WASD键的暂停和恢复
"""

import time
import sys
import os

# 添加项目根目录到路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from auto_trigger_system import get_trigger_system
from keyboard_controller import get_keyboard_controller

def test_wasd_stop_functionality():
    """测试WASD键停止功能"""
    print("🧪 开始测试开火时停止WASD键移动功能")
    print("=" * 60)
    
    # 获取扳机系统和键盘控制器
    trigger_system = get_trigger_system()
    keyboard_controller = get_keyboard_controller()
    
    # 启用扳机系统
    trigger_system.enabled = True
    print(f"✅ 扳机系统状态: {'启用' if trigger_system.enabled else '禁用'}")
    
    # 启动键盘监控
    trigger_system.start_keyboard_monitoring()
    print("✅ 键盘监控已启动")
    
    # 设置测试参数
    trigger_system.set_alignment_threshold(1.0)  # 非常宽松的阈值，容易触发
    trigger_system.set_shots_per_trigger(3)  # 3发连射
    trigger_system.set_cooldown_duration(0.1)  # 短冷却时间
    
    print(f"✅ 测试参数设置完成:")
    print(f"   - 对齐阈值: {trigger_system.alignment_threshold}像素")
    print(f"   - 连发数量: {trigger_system.shots_per_trigger}发")
    print(f"   - 冷却时间: {trigger_system.cooldown_duration}秒")
    print(f"   - 键盘停止功能: {'启用' if trigger_system.keyboard_stop_enabled else '禁用'}")
    
    # 测试场景
    test_scenarios = [
        {
            'name': '完美对齐测试',
            'target_x': 0.5,
            'target_y': 0.5,
            'crosshair_x': 0.5,
            'crosshair_y': 0.5,
            'expected_fire': True
        },
        {
            'name': '轻微偏移测试',
            'target_x': 0.501,
            'target_y': 0.501,
            'crosshair_x': 0.5,
            'crosshair_y': 0.5,
            'expected_fire': True
        },
        {
            'name': '超出阈值测试',
            'target_x': 0.52,
            'target_y': 0.52,
            'crosshair_x': 0.5,
            'crosshair_y': 0.5,
            'expected_fire': False
        }
    ]
    
    print("\n🎯 开始测试场景:")
    print("-" * 40)
    
    for i, scenario in enumerate(test_scenarios, 1):
        print(f"\n📋 测试场景 {i}: {scenario['name']}")
        print(f"   目标位置: ({scenario['target_x']}, {scenario['target_y']})")
        print(f"   准星位置: ({scenario['crosshair_x']}, {scenario['crosshair_y']})")
        print(f"   预期结果: {'开火' if scenario['expected_fire'] else '不开火'}")
        
        # 显示键盘状态
        kb_status = keyboard_controller.get_status()
        print(f"   键盘状态: 监控={kb_status.get('is_monitoring', False)}, 暂停={kb_status.get('is_paused', False)}")
        
        # 模拟检测到的目标中心点
        detection_center = (scenario['crosshair_x'], scenario['crosshair_y'])
        
        # 执行测试
        start_time = time.time()
        fired = trigger_system.check_and_fire(
            scenario['target_x'], 
            scenario['target_y'], 
            detection_center,
            0.0  # headshot_offset
        )
        end_time = time.time()
        
        # 检查结果
        result = "✅ 通过" if fired == scenario['expected_fire'] else "❌ 失败"
        print(f"   实际结果: {'开火' if fired else '不开火'}")
        print(f"   测试结果: {result}")
        print(f"   执行时间: {(end_time - start_time) * 1000:.1f}ms")
        
        # 显示键盘状态变化
        kb_status_after = keyboard_controller.get_status()
        print(f"   键盘状态(后): 监控={kb_status_after.get('is_monitoring', False)}, 暂停={kb_status_after.get('is_paused', False)}")
        
        # 等待冷却
        if fired:
            print("   ⏳ 等待冷却...")
            time.sleep(trigger_system.cooldown_duration + 0.1)
    
    print("\n📊 测试统计:")
    print("-" * 40)
    status = trigger_system.get_status_info()
    print(f"总触发次数: {status['total_triggers']}")
    print(f"总射击次数: {status['total_shots']}")
    print(f"当前状态: {'冷却中' if status['is_on_cooldown'] else '待机'}")
    print(f"冷却剩余时间: {status['cooldown_remaining']:.2f}秒")
    
    # 显示键盘控制器最终状态
    final_kb_status = keyboard_controller.get_status()
    print(f"\n🎹 键盘控制器最终状态:")
    print(f"   监控状态: {final_kb_status.get('is_monitoring', False)}")
    print(f"   暂停状态: {final_kb_status.get('is_paused', False)}")
    print(f"   按下的键: {final_kb_status.get('pressed_keys', [])}")
    print(f"   阻止的键: {final_kb_status.get('blocked_keys', [])}")
    print(f"   当前WASD按键: {final_kb_status.get('current_wasd_pressed', [])}")
    
    # 停止监控
    trigger_system.stop_keyboard_monitoring()
    print("\n✅ 测试完成，键盘监控已停止")

def test_manual_keyboard_control():
    """手动测试键盘控制功能"""
    print("\n🎹 手动键盘控制测试")
    print("=" * 40)
    print("请按照提示进行操作:")
    print("1. 按住任意WASD键")
    print("2. 观察键盘控制的暂停和恢复")
    print("3. 按 Ctrl+C 退出测试")
    
    keyboard_controller = get_keyboard_controller()
    keyboard_controller.start_monitoring()
    
    try:
        while True:
            # 显示当前按下的WASD键
            pressed_keys = keyboard_controller.get_pressed_wasd_keys()
            if pressed_keys:
                print(f"🎮 当前按下的WASD键: {list(pressed_keys)}")
            
            # 模拟暂停和恢复
            print("⏸️ 模拟开火 - 暂停WASD键...")
            keyboard_controller.pause_movement()
            time.sleep(2)
            
            print("▶️ 开火结束 - 恢复WASD键...")
            keyboard_controller.resume_movement()
            time.sleep(3)
            
    except KeyboardInterrupt:
        print("\n🛑 手动测试已停止")
        keyboard_controller.stop_monitoring()

if __name__ == "__main__":
    try:
        # 运行自动测试
        test_wasd_stop_functionality()
        
        # 询问是否进行手动测试
        choice = input("\n是否进行手动键盘控制测试? (y/n): ").lower()
        if choice == 'y':
            test_manual_keyboard_control()
            
    except KeyboardInterrupt:
        print("\n🛑 测试被用户中断")
    except Exception as e:
        print(f"\n❌ 测试过程中发生错误: {e}")
        import traceback
        traceback.print_exc()
    finally:
        print("\n👋 测试程序结束")