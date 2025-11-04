#!/usr/bin/env python3
"""
G-Hub 游戏内鼠标移动测试脚本
专门用于测试进入游戏后的G-Hub鼠标控制功能

使用方法:
1. 启动此脚本
2. 进入游戏 (如 VALORANT)
3. 按住 Ctrl 键测试鼠标移动
4. 按 Q 键退出测试

功能特点:
- 自动检测并激活游戏窗口
- 多种鼠标移动模式测试
- 实时显示测试状态
- 安全的退出机制
"""

import time
import win32api
import win32con
import win32gui
import sys
import os
import threading
from datetime import datetime

# 添加项目根目录到路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from mouse_driver.MouseMove import ghub_move
    print("✅ 成功导入 G-Hub 鼠标驱动")
except ImportError as e:
    print(f"❌ 导入 G-Hub 驱动失败: {e}")
    print("请确保 mouse_driver 模块已正确安装")
    sys.exit(1)

# 配置参数
MOVEMENT_AMP = 0.4  # 鼠标移动幅度
TEST_PATTERNS = [
    "circle",      # 圆形移动
    "square",      # 方形移动
    "line",        # 直线移动
    "random"       # 随机移动
]
CURRENT_PATTERN = 0

class GameWindowManager:
    """游戏窗口管理器"""
    
    def __init__(self):
        self.target_windows = [
            "VALORANT",
            "Counter-Strike",
            "Apex Legends",
            "Overwatch",
            "Call of Duty"
        ]
        self.active_window = None
        
    def find_game_window(self):
        """查找并激活游戏窗口"""
        def enum_windows_callback(hwnd, windows):
            if win32gui.IsWindowVisible(hwnd):
                window_title = win32gui.GetWindowText(hwnd)
                windows.append((hwnd, window_title))
            return True
        
        windows = []
        win32gui.EnumWindows(enum_windows_callback, windows)
        
        # 查找目标游戏窗口
        for hwnd, title in windows:
            for target in self.target_windows:
                if target.lower() in title.lower():
                    print(f"🎮 发现游戏窗口: {title}")
                    self.active_window = hwnd
                    return hwnd
        
        print("⚠️ 未发现已知游戏窗口，将使用当前活动窗口")
        return win32gui.GetForegroundWindow()
    
    def activate_window(self, hwnd):
        """激活指定窗口"""
        try:
            win32gui.SetForegroundWindow(hwnd)
            win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
            time.sleep(0.5)  # 等待窗口激活
            print("✅ 游戏窗口已激活")
            return True
        except Exception as e:
            print(f"❌ 激活窗口失败: {e}")
            return False

class MouseMovementTester:
    """鼠标移动测试器"""
    
    def __init__(self):
        self.running = False
        self.test_mode = "manual"  # manual, auto
        self.pattern_index = 0
        self.move_count = 0
        
    def get_movement_pattern(self, pattern_name, step):
        """获取移动模式的坐标"""
        if pattern_name == "circle":
            import math
            angle = (step * 10) % 360
            x = int(20 * math.cos(math.radians(angle)))
            y = int(20 * math.sin(math.radians(angle)))
            return x, y
            
        elif pattern_name == "square":
            cycle = step % 80
            if cycle < 20:
                return 2, 0
            elif cycle < 40:
                return 0, 2
            elif cycle < 60:
                return -2, 0
            else:
                return 0, -2
                
        elif pattern_name == "line":
            direction = (step // 20) % 4
            if direction == 0:
                return 3, 0
            elif direction == 1:
                return 0, 3
            elif direction == 2:
                return -3, 0
            else:
                return 0, -3
                
        elif pattern_name == "random":
            import random
            return random.randint(-5, 5), random.randint(-5, 5)
            
        return 0, 0
    
    def test_ghub_movement(self):
        """测试G-Hub鼠标移动"""
        step = 0
        last_pattern_switch = time.time()
        
        while self.running:
            try:
                # 检测 Ctrl 键状态
        # Check for Ctrl key (Ctrl=0x11)
        ctrl_pressed = win32api.GetKeyState(0x11) < 0
        
        if ctrl_pressed:
                    # 自动切换测试模式 (每5秒切换一次)
                    if time.time() - last_pattern_switch > 5:
                        self.pattern_index = (self.pattern_index + 1) % len(TEST_PATTERNS)
                        last_pattern_switch = time.time()
                        print(f"🔄 切换到测试模式: {TEST_PATTERNS[self.pattern_index]}")
                    
                    # 获取当前模式的移动坐标
                    pattern = TEST_PATTERNS[self.pattern_index]
                    x, y = self.get_movement_pattern(pattern, step)
                    
                    # 应用移动幅度
                    final_x = int(x * MOVEMENT_AMP)
                    final_y = int(y * MOVEMENT_AMP)
                    
                    # 执行鼠标移动
                    if final_x != 0 or final_y != 0:
                        ghub_move(final_x, final_y)
                        self.move_count += 1
                        
                        if self.move_count % 50 == 0:
                            print(f"🖱️ 已执行 {self.move_count} 次移动 (模式: {pattern})")
                    
                    step += 1
                
                # 检测退出键
                if win32api.GetAsyncKeyState(ord('Q')) & 0x8000:
                    print("🛑 检测到退出键 (Q)，正在停止测试...")
                    self.running = False
                    break
                
                time.sleep(0.01)  # 100Hz 更新频率
                
            except Exception as e:
                print(f"❌ 鼠标移动测试出错: {e}")
                time.sleep(0.1)

def print_instructions():
    """打印使用说明"""
    print("\n" + "="*60)
    print("🎯 G-Hub 游戏内鼠标移动测试脚本")
    print("="*60)
    print("📋 使用说明:")
    print("   1. 确保已安装并运行 Logitech G-Hub 软件")
    print("   2. 进入游戏 (VALORANT, CS:GO 等)")
    print("   3. 按住 Ctrl 键激活鼠标移动测试")
        print("   4. 松开 Ctrl 键停止移动")
    print("   5. 按 Q 键退出测试程序")
    print("\n🔧 测试模式:")
    for i, pattern in enumerate(TEST_PATTERNS):
        print(f"   {i+1}. {pattern.capitalize()} - 每5秒自动切换")
    print("\n⚠️ 注意事项:")
    print("   • 请在安全的测试环境中使用")
    print("   • 确保游戏窗口处于活动状态")
    print("   • 如有异常，立即按 Q 键退出")
    print("="*60)

def main():
    """主函数"""
    print_instructions()
    
    # 初始化组件
    window_manager = GameWindowManager()
    mouse_tester = MouseMovementTester()
    
    # 查找并激活游戏窗口
    print("\n🔍 正在查找游戏窗口...")
    game_window = window_manager.find_game_window()
    
    if game_window:
        print("⏳ 3秒后开始测试，请准备...")
        for i in range(3, 0, -1):
            print(f"   {i}...")
            time.sleep(1)
        
        # 激活游戏窗口
        if window_manager.activate_window(game_window):
            print("\n🚀 开始 G-Hub 鼠标移动测试!")
            print("💡 按住 Ctrl 键开始测试，按 Q 键退出")
            
            # 启动测试
            mouse_tester.running = True
            
            try:
                mouse_tester.test_ghub_movement()
            except KeyboardInterrupt:
                print("\n🛑 用户中断测试")
            finally:
                mouse_tester.running = False
                print("✅ 测试已结束")
        else:
            print("❌ 无法激活游戏窗口")
    else:
        print("❌ 未找到游戏窗口")
    
    print("\n👋 感谢使用 G-Hub 鼠标移动测试脚本!")

if __name__ == "__main__":
    main()