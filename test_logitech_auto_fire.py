#!/usr/bin/env python3
"""
罗技G-Hub驱动自动开火功能测试脚本
测试使用罗技驱动进行鼠标点击的自动开火功能

使用方法:
1. 确保Logitech G-Hub软件已安装并运行
2. 以管理员权限运行此脚本: python test_logitech_auto_fire.py
3. 按照提示进行测试

特点:
- 测试G-Hub驱动鼠标点击功能
- 验证自动开火逻辑
- 安全的测试环境
"""

import time
import sys
import os

# 添加项目根目录到路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_ghub_click_import():
    """测试G-Hub驱动点击功能导入"""
    try:
        from mouse_driver.MouseMove import ghub_click, ghub_move
        print("✅ G-Hub驱动点击功能导入成功")
        return ghub_click, ghub_move
    except ImportError as e:
        print(f"❌ G-Hub驱动导入失败: {e}")
        print("请确保:")
        print("  1. Logitech G-Hub软件已安装并运行")
        print("  2. mouse_driver模块存在")
        print("  3. 以管理员权限运行此脚本")
        return None, None

def test_auto_fire_config():
    """测试自动开火配置"""
    try:
        from config import autoFire, autoFireShots, autoFireDelay, autoFireKey
        print("✅ 自动开火配置导入成功")
        print(f"  - 自动开火启用: {autoFire}")
        print(f"  - 开火次数: {autoFireShots}")
        print(f"  - 开火延迟: {autoFireDelay}ms")
        print(f"  - 开火按键: {autoFireKey}")
        return autoFire, autoFireShots, autoFireDelay, autoFireKey
    except ImportError as e:
        print(f"❌ 配置导入失败: {e}")
        return None, None, None, None

def test_ghub_click_functionality(ghub_click):
    """测试G-Hub点击功能"""
    print("\n🧪 测试G-Hub鼠标点击功能...")
    
    # 测试左键点击
    print("测试左键点击...")
    try:
        ghub_click("left")
        print("✅ 左键点击测试成功")
        time.sleep(0.5)
    except Exception as e:
        print(f"❌ 左键点击测试失败: {e}")
        return False
    
    # 测试右键点击
    print("测试右键点击...")
    try:
        ghub_click("right")
        print("✅ 右键点击测试成功")
        time.sleep(0.5)
    except Exception as e:
        print(f"❌ 右键点击测试失败: {e}")
        return False
    
    return True

def simulate_auto_fire(ghub_click, shots=2, delay=100, key="left_click"):
    """模拟自动开火功能"""
    print(f"\n🔥 模拟自动开火功能 ({shots}发, 延迟{delay}ms, 按键{key})...")
    
    try:
        for i in range(shots):
            if key == "left_click":
                ghub_click("left")
                print(f"[AUTO_FIRE] 🔥 第{i+1}发开火 (G-Hub左键)")
            elif key == "right_click":
                ghub_click("right")
                print(f"[AUTO_FIRE] 🔥 第{i+1}发开火 (G-Hub右键)")
            
            # 如果不是最后一发，等待指定延迟
            if i < shots - 1:
                time.sleep(delay / 1000.0)  # 转换毫秒为秒
        
        print(f"[AUTO_FIRE] ✅ 自动开火完成，共{shots}发 (使用G-Hub驱动)")
        return True
        
    except Exception as e:
        print(f"[ERROR] 自动开火失败: {e}")
        return False

def test_different_fire_keys(ghub_click):
    """测试不同的开火按键"""
    print("\n🎯 测试不同开火按键...")
    
    test_configs = [
        {"key": "left_click", "shots": 2, "delay": 100},
        {"key": "right_click", "shots": 1, "delay": 50},
        {"key": "left_click", "shots": 3, "delay": 150}
    ]
    
    for i, config in enumerate(test_configs):
        print(f"\n--- 测试配置 {i+1} ---")
        success = simulate_auto_fire(ghub_click, **config)
        if not success:
            return False
        time.sleep(1)  # 测试间隔
    
    return True

def main():
    """主测试函数"""
    print("=" * 50)
    print("🎮 罗技G-Hub驱动自动开火功能测试")
    print("=" * 50)
    
    # 测试导入
    ghub_click, ghub_move = test_ghub_click_import()
    if not ghub_click:
        return
    
    # 测试配置
    autoFire, autoFireShots, autoFireDelay, autoFireKey = test_auto_fire_config()
    if autoFire is None:
        return
    
    print("\n" + "=" * 30)
    print("开始功能测试...")
    print("=" * 30)
    
    # 测试基础点击功能
    if not test_ghub_click_functionality(ghub_click):
        print("❌ 基础点击功能测试失败")
        return
    
    # 等待用户确认
    print("\n⚠️  注意: 接下来将进行自动开火测试")
    print("请确保鼠标光标在安全区域（如桌面空白处）")
    input("按回车键继续测试...")
    
    # 测试配置的自动开火
    print(f"\n🔥 使用当前配置测试自动开火...")
    success = simulate_auto_fire(ghub_click, autoFireShots, autoFireDelay, autoFireKey)
    if not success:
        print("❌ 配置的自动开火测试失败")
        return
    
    # 测试不同配置
    success = test_different_fire_keys(ghub_click)
    if not success:
        print("❌ 不同配置测试失败")
        return
    
    print("\n" + "=" * 50)
    print("🎉 所有测试完成！")
    print("✅ G-Hub驱动自动开火功能正常工作")
    print("✅ 支持左键和右键点击")
    print("✅ 支持可配置的开火次数和延迟")
    print("=" * 50)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  测试被用户中断")
    except Exception as e:
        print(f"\n❌ 测试过程中发生错误: {e}")
    finally:
        print("\n测试结束")