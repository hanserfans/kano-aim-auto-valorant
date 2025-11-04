#!/usr/bin/env python3
"""
Arduino连接测试脚本
验证Arduino固件是否正确烧录和工作
"""

import sys
import time
from arduino_mouse_driver import ArduinoMouseDriver

def test_arduino_connection():
    """测试Arduino连接和基本功能"""
    print("🧪 Arduino连接测试")
    print("="*40)
    
    # 初始化驱动
    print("📡 初始化Arduino驱动...")
    driver = ArduinoMouseDriver()
    
    # 尝试连接
    print("🔌 尝试连接Arduino...")
    if driver.connect():
        print("✅ Arduino连接成功!")
        
        # 检查连接状态
        if driver.is_arduino_connected:
            print("✅ Arduino状态: 已连接并就绪")
            
            # 测试基本命令
            print("\n🎯 测试鼠标控制功能...")
            
            try:
                # 测试小幅移动
                print("  📍 测试鼠标移动 (5, 5)...")
                driver.move_mouse(5, 5)
                time.sleep(0.5)
                
                print("  📍 测试鼠标移动 (-5, -5)...")
                driver.move_mouse(-5, -5)
                time.sleep(0.5)
                
                print("  🖱️  测试左键点击...")
                driver.click_mouse("left")
                time.sleep(0.5)
                
                print("✅ 所有测试通过!")
                print("\n🎉 Arduino驱动工作正常，可以在AI-Aimbot中使用")
                
                return True
                
            except Exception as e:
                print(f"❌ 功能测试失败: {e}")
                return False
        else:
            print("❌ Arduino连接状态异常")
            return False
    else:
        print("❌ Arduino连接失败")
        print("\n可能的原因:")
        print("  - 固件未正确烧录")
        print("  - Arduino未连接或端口被占用")
        print("  - USB线是充电线（非数据线）")
        print("\n解决方案:")
        print("  1. 运行: python burn_arduino_firmware.py")
        print("  2. 按照指导重新烧录固件")
        return False

def main():
    """主函数"""
    try:
        success = test_arduino_connection()
        
        if success:
            print("\n" + "="*50)
            print("🚀 Arduino驱动已就绪!")
            print("现在可以在AI-Aimbot中享受硬件级精确控制")
            print("="*50)
            sys.exit(0)
        else:
            print("\n" + "="*50)
            print("❌ Arduino驱动测试失败")
            print("请运行烧录助手: python burn_arduino_firmware.py")
            print("="*50)
            sys.exit(1)
            
    except KeyboardInterrupt:
        print("\n\n👋 测试被用户取消")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ 测试过程中发生错误: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()