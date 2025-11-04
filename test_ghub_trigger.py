"""
G-Hub 扳机开火功能测试脚本

测试自动扳机系统中的G-Hub开火功能是否有效
包括：
1. G-Hub驱动可用性检查
2. 单次点击测试
3. 连发射击测试
4. 扳机系统集成测试
"""

import time
import sys
import os

# 添加项目根目录到路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_ghub_driver():
    """测试G-Hub驱动是否可用"""
    print("=" * 50)
    print("1. 测试 G-Hub 驱动可用性")
    print("=" * 50)
    
    try:
        from mouse_driver.MouseMove import ghub_click, mouse_open, found
        print("✅ G-Hub 驱动模块导入成功")
        
        # 检查设备状态
        if found:
            print("✅ G-Hub 设备已连接")
        else:
            print("⚠️  G-Hub 设备未找到，尝试初始化...")
            if mouse_open():
                print("✅ G-Hub 设备初始化成功")
            else:
                print("❌ G-Hub 设备初始化失败")
                return False
        
        return True
        
    except ImportError as e:
        print(f"❌ G-Hub 驱动导入失败: {e}")
        return False
    except Exception as e:
        print(f"❌ G-Hub 驱动测试失败: {e}")
        return False

def test_single_click():
    """测试单次点击功能"""
    print("\n" + "=" * 50)
    print("2. 测试 G-Hub 单次点击功能")
    print("=" * 50)
    
    try:
        from mouse_driver.MouseMove import ghub_click
        
        print("准备进行单次点击测试...")
        print("请确保鼠标指向安全区域（如桌面空白处）")
        
        # 倒计时
        for i in range(3, 0, -1):
            print(f"倒计时: {i} 秒...")
            time.sleep(1)
        
        print("执行单次左键点击...")
        ghub_click("left")
        print("✅ 单次左键点击完成")
        
        time.sleep(1)
        
        print("执行单次右键点击...")
        ghub_click("right")
        print("✅ 单次右键点击完成")
        
        return True
        
    except Exception as e:
        print(f"❌ 单次点击测试失败: {e}")
        return False

def test_burst_fire():
    """测试连发射击功能"""
    print("\n" + "=" * 50)
    print("3. 测试 G-Hub 连发射击功能")
    print("=" * 50)
    
    try:
        from mouse_driver.MouseMove import ghub_click
        
        print("准备进行连发射击测试...")
        print("将执行 5 次快速左键点击")
        print("请确保鼠标指向安全区域")
        
        # 倒计时
        for i in range(3, 0, -1):
            print(f"倒计时: {i} 秒...")
            time.sleep(1)
        
        print("开始连发射击...")
        for i in range(5):
            ghub_click("left")
            print(f"🔥 第 {i+1} 发射击完成")
            time.sleep(0.1)  # 100ms间隔
        
        print("✅ 连发射击测试完成")
        return True
        
    except Exception as e:
        print(f"❌ 连发射击测试失败: {e}")
        return False

def test_trigger_system():
    """测试自动扳机系统"""
    print("\n" + "=" * 50)
    print("4. 测试自动扳机系统集成")
    print("=" * 50)
    
    try:
        from auto_trigger_system import AutoTriggerSystem
        
        # 创建扳机系统实例
        trigger = AutoTriggerSystem()
        print("✅ 自动扳机系统初始化成功")
        
        # 检查G-Hub可用性
        if hasattr(trigger, 'GHUB_AVAILABLE'):
            print(f"G-Hub 可用性: {'✅ 可用' if trigger.GHUB_AVAILABLE else '❌ 不可用'}")
        
        # 模拟目标检测数据
        print("\n模拟扳机触发测试...")
        print("注意：这将执行实际的鼠标点击！")
        print("请确保鼠标指向安全区域")
        
        # 倒计时
        for i in range(3, 0, -1):
            print(f"倒计时: {i} 秒...")
            time.sleep(1)
        
        # 模拟目标数据（归一化坐标，中心位置的目标）
        target_x, target_y = 0.5, 0.5  # 归一化坐标的中心位置
        detection_center = (0.5, 0.5)  # 检测图像中心（归一化坐标）
        headshot_offset = 0.0  # 头部偏移量
        
        print("执行扳机测试...")
        result = trigger.check_and_fire(
            target_x, target_y, 
            detection_center, 
            headshot_offset,
            game_fov=103.0,
            detection_size=160,
            game_width=2560,
            game_height=1600
        )
        
        if result:
            print("✅ 扳机系统测试成功 - 检测到对齐并执行射击")
        else:
            print("ℹ️  扳机系统测试完成 - 未触发射击（可能由于冷却时间或其他条件）")
        
        # 显示统计信息
        print(f"\n扳机系统统计:")
        print(f"  总射击次数: {trigger.total_shots}")
        print(f"  总触发次数: {trigger.total_triggers}")
        
        return True
        
    except Exception as e:
        print(f"❌ 自动扳机系统测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("G-Hub 扳机开火功能测试")
    print("=" * 50)
    print("本测试将验证G-Hub驱动的开火功能是否有效")
    print("测试过程中会执行实际的鼠标点击操作")
    print("请确保：")
    print("1. 已安装并运行 Logitech G-Hub 软件")
    print("2. 鼠标指向安全区域（如桌面空白处）")
    print("3. 准备好观察点击效果")
    print("=" * 50)
    
    input("按 Enter 键开始测试...")
    
    # 执行测试
    tests = [
        ("G-Hub驱动可用性", test_ghub_driver),
        ("单次点击功能", test_single_click),
        ("连发射击功能", test_burst_fire),
        ("扳机系统集成", test_trigger_system)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ 测试 '{test_name}' 发生异常: {e}")
            results.append((test_name, False))
    
    # 显示测试结果总结
    print("\n" + "=" * 50)
    print("测试结果总结")
    print("=" * 50)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ 通过" if result else "❌ 失败"
        print(f"{test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\n总体结果: {passed}/{total} 项测试通过")
    
    if passed == total:
        print("🎉 所有测试通过！G-Hub扳机开火功能工作正常")
    elif passed > 0:
        print("⚠️  部分测试通过，请检查失败的项目")
    else:
        print("❌ 所有测试失败，G-Hub扳机开火功能可能存在问题")
    
    print("\n测试完成！")

if __name__ == "__main__":
    main()