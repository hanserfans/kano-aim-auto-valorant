#!/usr/bin/env python3
"""
真实鼠标点击测试脚本
测试扳机系统的实际点击功能
"""

import time
import sys
import os
import threading
from pynput import mouse, keyboard
from pynput.mouse import Button, Listener as MouseListener
from pynput.keyboard import Key, Listener as KeyboardListener

# 添加项目路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from auto_trigger_system import AutoTriggerSystem
    import config
except ImportError as e:
    print(f"❌ 导入模块失败: {e}")
    print("请确保 auto_trigger_system.py 和 config.py 存在")
    sys.exit(1)

class RealMouseClickTest:
    def __init__(self):
        self.running = False
        self.click_count = 0
        self.test_duration = 30  # 测试30秒
        self.start_time = None
        
        # 初始化扳机系统
        try:
            self.trigger_system = AutoTriggerSystem()
            print("✅ 扳机系统初始化成功")
        except Exception as e:
            print(f"❌ 扳机系统初始化失败: {e}")
            sys.exit(1)
        
        # 监听器
        self.mouse_listener = None
        self.keyboard_listener = None
        
    def on_click(self, x, y, button, pressed):
        """鼠标点击事件监听"""
        if pressed and button == Button.left:
            self.click_count += 1
            current_time = time.time()
            elapsed = current_time - self.start_time if self.start_time else 0
            print(f"🎯 检测到鼠标左键点击 #{self.click_count} - 位置: ({x}, {y}) - 时间: {elapsed:.2f}s")
    
    def on_key_press(self, key):
        """键盘按键事件监听"""
        try:
            if key == Key.esc:
                print("\n🛑 检测到ESC键，停止测试...")
                self.stop_test()
                return False
            elif key.char == 'q':
                print("\n🛑 检测到Q键，停止测试...")
                self.stop_test()
                return False
        except AttributeError:
            pass
    
    def test_trigger_system(self):
        """测试扳机系统的实际点击功能"""
        print("\n🎯 开始真实鼠标点击测试")
        print("=" * 50)
        
        # 检查扳机系统状态
        print(f"📊 扳机系统状态:")
        print(f"   - 启用状态: {self.trigger_system.enabled}")
        print(f"   - 当前预设: {self.trigger_system.current_preset}")
        print(f"   - 精确角度阈值: {self.trigger_system.precise_angle_threshold}°")
        print(f"   - 普通角度阈值: {self.trigger_system.angle_threshold}°")
        print(f"   - 冷却时间: {self.trigger_system.cooldown_duration}s")
        print(f"   - 每次射击数: {self.trigger_system.shots_per_trigger}")
        
        if not self.trigger_system.enabled:
            print("⚠️  扳机系统未启用，正在启用...")
            self.trigger_system.enabled = True
        
        print("\n🎮 测试说明:")
        print("1. 测试将运行30秒")
        print("2. 脚本会监听所有鼠标左键点击")
        print("3. 按 ESC 或 Q 键可提前结束测试")
        print("4. 请在游戏中或任何窗口中测试点击")
        
        # 倒计时
        for i in range(3, 0, -1):
            print(f"\n⏰ {i}秒后开始测试...")
            time.sleep(1)
        
        print("\n🚀 测试开始！")
        self.start_time = time.time()
        self.running = True
        
        # 启动监听器
        self.mouse_listener = MouseListener(on_click=self.on_click)
        self.keyboard_listener = KeyboardListener(on_press=self.on_key_press)
        
        self.mouse_listener.start()
        self.keyboard_listener.start()
        
        # 模拟一些测试点击（可选）
        self.simulate_trigger_tests()
        
        # 等待测试完成
        try:
            while self.running:
                elapsed = time.time() - self.start_time
                if elapsed >= self.test_duration:
                    print(f"\n⏰ 测试时间到 ({self.test_duration}秒)")
                    break
                time.sleep(0.1)
        except KeyboardInterrupt:
            print("\n🛑 用户中断测试")
        
        self.stop_test()
    
    def simulate_trigger_tests(self):
        """模拟一些扳机测试场景"""
        def run_simulation():
            time.sleep(2)  # 等待2秒开始模拟
            
            print("\n🔧 开始模拟扳机测试...")
            
            # 模拟不同的对齐情况
            test_cases = [
                {"name": "完全对齐", "angle_offset": 0.0},
                {"name": "轻微偏移", "angle_offset": 0.1},
                {"name": "中等偏移", "angle_offset": 0.2},
                {"name": "较大偏移", "angle_offset": 0.4},
            ]
            
            for i, case in enumerate(test_cases):
                if not self.running:
                    break
                    
                print(f"\n🎯 测试场景 {i+1}: {case['name']} (角度偏移: {case['angle_offset']}°)")
                
                # 模拟检测数据
                normalized_coords = (0.5, 0.5)  # 屏幕中心
                detection_center = (960, 540)   # 1920x1080屏幕中心
                game_fov = 90
                detection_size = (50, 50)
                game_dimensions = (1920, 1080)
                
                # 添加一些偏移来模拟不同的对齐情况
                offset_x = case['angle_offset'] * 10  # 转换为像素偏移
                detection_center = (detection_center[0] + offset_x, detection_center[1])
                
                try:
                    # 调用扳机系统检查
                    result = self.trigger_system.check_and_fire(
                        normalized_coords,
                        detection_center,
                        game_fov,
                        detection_size,
                        game_dimensions
                    )
                    
                    if result:
                        print(f"   ✅ 扳机触发 - 预期会有鼠标点击")
                    else:
                        print(f"   ❌ 扳机未触发 - 偏移过大")
                        
                except Exception as e:
                    print(f"   ⚠️  扳机测试出错: {e}")
                
                time.sleep(1)  # 等待1秒再进行下一个测试
        
        # 在后台线程中运行模拟
        simulation_thread = threading.Thread(target=run_simulation)
        simulation_thread.daemon = True
        simulation_thread.start()
    
    def stop_test(self):
        """停止测试"""
        self.running = False
        
        if self.mouse_listener:
            self.mouse_listener.stop()
        if self.keyboard_listener:
            self.keyboard_listener.stop()
        
        # 显示测试结果
        elapsed = time.time() - self.start_time if self.start_time else 0
        print(f"\n📊 测试结果:")
        print(f"   - 测试时长: {elapsed:.2f}秒")
        print(f"   - 检测到的点击次数: {self.click_count}")
        print(f"   - 平均点击频率: {self.click_count/elapsed:.2f} 次/秒" if elapsed > 0 else "   - 平均点击频率: 0 次/秒")
        
        if self.click_count > 0:
            print("✅ 鼠标点击功能正常工作")
        else:
            print("⚠️  未检测到任何鼠标点击")
            print("   可能原因:")
            print("   1. 扳机系统未正确触发")
            print("   2. 鼠标驱动问题")
            print("   3. 权限不足")
        
        print("\n🏁 测试完成")

def main():
    """主函数"""
    print("🎯 真实鼠标点击测试工具")
    print("=" * 50)
    
    try:
        tester = RealMouseClickTest()
        tester.test_trigger_system()
    except KeyboardInterrupt:
        print("\n🛑 用户中断程序")
    except Exception as e:
        print(f"\n❌ 程序出错: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()