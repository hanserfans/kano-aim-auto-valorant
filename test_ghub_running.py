#!/usr/bin/env python3
"""
测试 G-Hub 运行后 g-input 是否工作
"""
import sys
import os

# 添加 g-input 路径
sys.path.append(r'f:\git\AI-Aimbot\mouse_driver\g-input-main\g-input-main')

try:
    import mouse
    print("✅ 成功导入 g-input mouse 模块")
    
    # 测试 mouse_open
    print("🔄 测试 mouse_open()...")
    result = mouse.mouse_open()
    print(f"mouse_open() 返回: {result}")
    
    if result:
        print("✅ G-Hub 设备初始化成功！")
        
        # 测试小幅移动
        print("🔄 测试鼠标移动...")
        mouse.mouse_move(5, 5)
        print("✅ 鼠标移动测试完成")
        
        # 关闭设备
        mouse.mouse_close()
        print("✅ 设备已关闭")
        
    else:
        print("❌ G-Hub 设备初始化失败")
        
except Exception as e:
    print(f"❌ 错误: {e}")
    import traceback
    traceback.print_exc()

print("\n测试完成！")