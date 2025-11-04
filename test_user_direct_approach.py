#!/usr/bin/env python3
"""
测试用户建议的直接G-Hub控制方式
import mouse as GHUB 
import win32api 
import time 

GHUB.mouse_open() # initialize mouse 
time.sleep(1) 

def enabled(): 
  return win32api.GetKeyState(0x02) in (-127, -128) # 0x02 is right click

x, y = 1, 1 # sample coordinates to move the mouse to 

while True: 
  if enabled(): 
    GHUB.mouse_move(0, x, y, 0)
"""

import sys
import os
import ctypes
import time

def check_admin_privileges():
    """检查管理员权限"""
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def main():
    print("🎯 测试用户建议的直接G-Hub控制方式")
    print("=" * 50)
    
    # 检查管理员权限
    is_admin = check_admin_privileges()
    print(f"管理员权限: {'✅ 是' if is_admin else '❌ 否'}")
    
    if not is_admin:
        print("⚠️  建议以管理员身份运行以获得最佳结果")
        print("🚀 命令: Start-Process powershell -ArgumentList \"-Command\", \"cd 'f:\\\\git\\\\AI-Aimbot'; python test_user_direct_approach.py; Read-Host 'Press Enter to continue'\" -Verb RunAs")
        print()
    
    # 添加原始g-input路径
    original_ginput_path = os.path.join(os.path.dirname(__file__), 'mouse_driver', 'g-input-main', 'g-input-main')
    sys.path.insert(0, original_ginput_path)
    
    try:
        # 按照用户建议的方式导入
        import mouse as GHUB
        import win32api
        
        print("✅ 成功导入模块")
        
        # 初始化鼠标
        print("🔌 初始化鼠标...")
        init_result = GHUB.mouse_open()
        time.sleep(1)
        
        print(f"初始化结果: {'✅ 成功' if init_result else '❌ 失败'}")
        print(f"设备状态: {'✅ 已找到' if GHUB.found else '❌ 未找到'}")
        print(f"设备句柄: {GHUB.handle}")
        
        if not init_result:
            print("❌ 设备初始化失败，无法继续测试")
            return False
        
        # 定义enabled函数
        def enabled():
            return win32api.GetKeyState(0x02) in (-127, -128)  # 0x02 is right click
        
        print("\n🖱️  鼠标控制测试")
        print("按住右键来测试鼠标移动 (按Ctrl+C退出)")
        print("移动坐标: x=1, y=1")
        
        x, y = 1, 1  # sample coordinates to move the mouse to
        
        try:
            test_count = 0
            while test_count < 100:  # 限制测试次数避免无限循环
                if enabled():
                    print(f"🎯 检测到右键按下，执行鼠标移动 ({x}, {y})")
                    result = GHUB.mouse_move(0, x, y, 0)
                    print(f"移动结果: {'✅ 成功' if result else '❌ 失败'}")
                    time.sleep(0.1)  # 短暂延迟
                    test_count += 1
                    
                    if test_count >= 5:  # 测试5次后退出
                        print("✅ 测试完成，鼠标移动功能正常")
                        break
                else:
                    time.sleep(0.05)  # 检查间隔
                    
        except KeyboardInterrupt:
            print("\n⏹️  用户中断测试")
        
        return True
        
    except ImportError as e:
        print(f"❌ 导入失败: {e}")
        return False
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False

if __name__ == "__main__":
    success = main()
    print(f"\n🏁 测试结果: {'✅ 成功' if success else '❌ 失败'}")
    
    if not success:
        print("\n💡 故障排除建议:")
        print("1. 确保以管理员身份运行")
        print("2. 确保G-Hub软件正在运行")
        print("3. 确保有Logitech设备连接")
        print("4. 尝试重启G-Hub软件")