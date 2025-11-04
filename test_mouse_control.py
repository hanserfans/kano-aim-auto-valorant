#!/usr/bin/env python3
"""
简化的G-Hub鼠标控制测试脚本
专注于基本的鼠标移动和点击功能测试
"""

import time
import sys
import os
import subprocess
import ctypes
from ctypes import wintypes

# 添加mouse_driver目录到路径
sys.path.append(os.path.join(os.path.dirname(__file__), 'mouse_driver'))

class SimpleMouseController:
    """简化的鼠标控制器"""
    
    def __init__(self):
        self.ghub_connected = False
        self.device_handle = None
        
        print("🎮 简化鼠标控制器初始化...")
        self._check_ghub_status()
        self._init_mouse_driver()
    
    def _check_ghub_status(self):
        """检查G-Hub软件状态"""
        print("🔍 检查G-Hub软件...")
        
        try:
            # 检查G-Hub进程
            result = subprocess.run(['tasklist', '/FI', 'IMAGENAME eq lghub*'], 
                                  capture_output=True, text=True, shell=True)
            
            if 'lghub' in result.stdout.lower():
                print("✅ G-Hub软件正在运行")
                
                # 显示运行的G-Hub进程
                lines = result.stdout.split('\n')
                for line in lines:
                    if 'lghub' in line.lower() and 'exe' in line.lower():
                        parts = line.split()
                        if len(parts) >= 2:
                            print(f"   进程: {parts[0]} (PID: {parts[1]})")
                return True
            else:
                print("❌ G-Hub软件未运行")
                return False
                
        except Exception as e:
            print(f"❌ 检查G-Hub进程失败: {e}")
            return False
    
    def _init_mouse_driver(self):
        """初始化鼠标驱动"""
        print("🔌 初始化G-Hub鼠标驱动...")
        
        try:
            # 导入鼠标驱动模块
            import MouseMove
            
            # 检查驱动是否找到设备
            if hasattr(MouseMove, 'found') and MouseMove.found:
                self.ghub_connected = True
                print("✅ G-Hub驱动连接成功")
                print(f"   设备句柄: {getattr(MouseMove, 'handle', 'Unknown')}")
            else:
                print("❌ G-Hub驱动连接失败")
                print("💡 可能的原因:")
                print("   1. G-Hub软件未运行")
                print("   2. 没有连接Logitech设备")
                print("   3. 驱动权限不足")
                
        except ImportError as e:
            print(f"❌ 导入鼠标驱动模块失败: {e}")
        except Exception as e:
            print(f"❌ 初始化驱动失败: {e}")
    
    def test_basic_movement(self):
        """测试基本鼠标移动"""
        print("\n🧪 测试基本鼠标移动...")
        
        if not self.ghub_connected:
            print("❌ G-Hub未连接，无法测试移动")
            return False
        
        try:
            import MouseMove
            
            # 获取当前鼠标位置
            current_pos = self.get_cursor_position()
            print(f"当前鼠标位置: {current_pos}")
            
            # 测试小幅移动
            print("测试向右移动 20 像素...")
            MouseMove.ghub_move(20, 0)
            time.sleep(0.5)
            
            new_pos = self.get_cursor_position()
            print(f"移动后位置: {new_pos}")
            
            # 测试向下移动
            print("测试向下移动 20 像素...")
            MouseMove.ghub_move(0, 20)
            time.sleep(0.5)
            
            final_pos = self.get_cursor_position()
            print(f"最终位置: {final_pos}")
            
            # 回到原位置
            print("回到原位置...")
            MouseMove.ghub_move(-20, -20)
            time.sleep(0.5)
            
            return_pos = self.get_cursor_position()
            print(f"返回位置: {return_pos}")
            
            print("✅ 基本移动测试完成")
            return True
            
        except Exception as e:
            print(f"❌ 移动测试失败: {e}")
            return False
    
    def test_click_function(self):
        """测试点击功能"""
        print("\n🖱️  测试点击功能...")
        
        if not self.ghub_connected:
            print("❌ G-Hub未连接，无法测试点击")
            return False
        
        try:
            import MouseMove
            
            print("测试左键点击...")
            MouseMove.ghub_click("left")
            time.sleep(0.5)
            
            print("测试右键点击...")
            MouseMove.ghub_click("right")
            time.sleep(0.5)
            
            print("✅ 点击功能测试完成")
            return True
            
        except Exception as e:
            print(f"❌ 点击测试失败: {e}")
            return False
    
    def test_continuous_movement(self):
        """测试连续移动"""
        print("\n🔄 测试连续移动...")
        
        if not self.ghub_connected:
            print("❌ G-Hub未连接，无法测试连续移动")
            return False
        
        try:
            import MouseMove
            
            print("执行圆形移动轨迹...")
            
            # 圆形移动
            import math
            for i in range(0, 360, 30):
                angle = math.radians(i)
                dx = int(10 * math.cos(angle))
                dy = int(10 * math.sin(angle))
                
                MouseMove.ghub_move(dx, dy)
                time.sleep(0.1)
            
            print("✅ 连续移动测试完成")
            return True
            
        except Exception as e:
            print(f"❌ 连续移动测试失败: {e}")
            return False
    
    def get_cursor_position(self):
        """获取当前鼠标位置"""
        try:
            # 使用Windows API获取鼠标位置
            class POINT(ctypes.Structure):
                _fields_ = [("x", ctypes.c_long), ("y", ctypes.c_long)]
            
            point = POINT()
            ctypes.windll.user32.GetCursorPos(ctypes.byref(point))
            return (point.x, point.y)
            
        except Exception as e:
            print(f"获取鼠标位置失败: {e}")
            return (0, 0)
    
    def run_full_test(self):
        """运行完整测试"""
        print("🚀 开始完整的鼠标控制测试")
        print("=" * 50)
        
        # 显示系统状态
        print(f"G-Hub连接状态: {'✅ 已连接' if self.ghub_connected else '❌ 未连接'}")
        
        if not self.ghub_connected:
            print("\n❌ 无法进行测试，G-Hub驱动未连接")
            print("💡 请确保:")
            print("   1. G-Hub软件正在运行")
            print("   2. 已连接Logitech设备")
            print("   3. 以管理员权限运行脚本")
            return False
        
        # 执行测试序列
        tests = [
            ("基本移动测试", self.test_basic_movement),
            ("点击功能测试", self.test_click_function),
            ("连续移动测试", self.test_continuous_movement)
        ]
        
        results = []
        for test_name, test_func in tests:
            print(f"\n{'='*20} {test_name} {'='*20}")
            try:
                result = test_func()
                results.append((test_name, result))
            except Exception as e:
                print(f"❌ {test_name}执行异常: {e}")
                results.append((test_name, False))
        
        # 显示测试结果
        print("\n" + "="*50)
        print("📊 测试结果总结:")
        print("="*50)
        
        passed = 0
        for test_name, result in results:
            status = "✅ 通过" if result else "❌ 失败"
            print(f"{test_name}: {status}")
            if result:
                passed += 1
        
        print(f"\n总计: {passed}/{len(results)} 项测试通过")
        
        if passed == len(results):
            print("🎉 所有测试通过！G-Hub鼠标控制功能正常")
        else:
            print("⚠️  部分测试失败，请检查G-Hub配置")
        
        return passed == len(results)


def main():
    """主函数"""
    print("🎮 G-Hub鼠标控制测试脚本")
    print("版本: 1.0")
    print("="*50)
    
    # 创建控制器并运行测试
    controller = SimpleMouseController()
    
    # 等待用户确认
    print("\n⚠️  注意: 测试将移动您的鼠标光标")
    input("按 Enter 键开始测试...")
    
    # 运行测试
    success = controller.run_full_test()
    
    print("\n🏁 测试完成")
    if success:
        print("✅ G-Hub鼠标控制功能完全正常，可用于游戏")
    else:
        print("❌ 存在问题，需要进一步调试")


if __name__ == "__main__":
    main()