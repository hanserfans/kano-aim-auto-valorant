"""
Arduino 键盘驱动测试脚本
功能：测试 Arduino 键盘控制器的各项功能
作者：AI-Aimbot 项目
版本：1.0
"""

import time
import sys
from arduino_keyboard_controller import ArduinoKeyboardController


def test_basic_connection():
    """测试基本连接功能"""
    print("=" * 50)
    print("测试 1: 基本连接功能")
    print("=" * 50)
    
    controller = ArduinoKeyboardController()
    
    # 查找设备
    print("查找 Arduino 设备...")
    ports = controller.find_arduino_ports()
    if not ports:
        print("❌ 未找到 Arduino 设备")
        return False
    
    print(f"✅ 找到 {len(ports)} 个可能的设备: {ports}")
    
    # 尝试连接
    print("尝试连接...")
    if controller.connect():
        print("✅ 连接成功")
        
        # 查询状态
        status = controller.query_arduino_status()
        if status:
            print("✅ 状态查询成功:")
            print(status)
        else:
            print("⚠️ 状态查询无响应")
        
        controller.disconnect()
        return True
    else:
        print("❌ 连接失败")
        return False


def test_individual_keys():
    """测试单个按键功能"""
    print("\n" + "=" * 50)
    print("测试 2: 单个按键功能")
    print("=" * 50)
    
    controller = ArduinoKeyboardController()
    
    if not controller.connect():
        print("❌ 连接失败，跳过测试")
        return False
    
    test_keys = ['w', 'a', 's', 'd']
    success_count = 0
    
    for key in test_keys:
        print(f"\n测试按键: {key.upper()}")
        
        # 按下
        print(f"  按下 {key.upper()}...")
        if controller.press_key(key):
            print("  ✅ 按下成功")
            time.sleep(1)
            
            # 弹起
            print(f"  弹起 {key.upper()}...")
            if controller.release_key(key):
                print("  ✅ 弹起成功")
                success_count += 1
            else:
                print("  ❌ 弹起失败")
        else:
            print("  ❌ 按下失败")
        
        time.sleep(0.5)
    
    controller.disconnect()
    
    print(f"\n测试结果: {success_count}/{len(test_keys)} 个按键测试通过")
    return success_count == len(test_keys)


def test_simultaneous_keys():
    """测试同时按下多个按键"""
    print("\n" + "=" * 50)
    print("测试 3: 同时按下多个按键")
    print("=" * 50)
    
    controller = ArduinoKeyboardController()
    
    if not controller.connect():
        print("❌ 连接失败，跳过测试")
        return False
    
    # 同时按下 W 和 D（向前右移动）
    print("同时按下 W 和 D...")
    success = True
    
    if controller.press_key('w') and controller.press_key('d'):
        print("✅ 同时按下成功")
        time.sleep(2)
        
        # 查询状态
        status = controller.query_arduino_status()
        if status:
            print("当前状态:")
            print(status)
        
        # 释放所有按键
        print("释放所有按键...")
        if controller.release_all_keys():
            print("✅ 释放成功")
        else:
            print("❌ 释放失败")
            success = False
    else:
        print("❌ 同时按下失败")
        success = False
    
    controller.disconnect()
    return success


def test_stress_test():
    """压力测试 - 快速按键操作"""
    print("\n" + "=" * 50)
    print("测试 4: 压力测试 - 快速按键操作")
    print("=" * 50)
    
    controller = ArduinoKeyboardController()
    
    if not controller.connect():
        print("❌ 连接失败，跳过测试")
        return False
    
    print("执行快速按键序列...")
    test_sequence = ['w', 'a', 's', 'd'] * 5  # 重复5次
    success_count = 0
    
    start_time = time.time()
    
    for i, key in enumerate(test_sequence):
        # 快速按下和弹起
        if controller.press_key(key):
            time.sleep(0.1)
            if controller.release_key(key):
                success_count += 1
            time.sleep(0.1)
        
        if (i + 1) % 4 == 0:
            print(f"  完成第 {(i + 1) // 4} 轮")
    
    end_time = time.time()
    
    # 确保所有按键都释放
    controller.release_all_keys()
    
    print(f"✅ 压力测试完成")
    print(f"  总操作数: {len(test_sequence)}")
    print(f"  成功操作: {success_count}")
    print(f"  耗时: {end_time - start_time:.2f} 秒")
    print(f"  成功率: {success_count / len(test_sequence) * 100:.1f}%")
    
    controller.disconnect()
    return success_count == len(test_sequence)


def test_error_handling():
    """测试错误处理"""
    print("\n" + "=" * 50)
    print("测试 5: 错误处理")
    print("=" * 50)
    
    controller = ArduinoKeyboardController()
    
    if not controller.connect():
        print("❌ 连接失败，跳过测试")
        return False
    
    # 测试无效按键
    print("测试无效按键...")
    invalid_keys = ['x', 'y', 'z', '1', '!']
    
    for key in invalid_keys:
        result = controller.press_key(key)
        if not result:
            print(f"  ✅ 正确拒绝无效按键: {key}")
        else:
            print(f"  ❌ 错误接受无效按键: {key}")
    
    # 测试重复按下
    print("\n测试重复按下同一按键...")
    controller.press_key('w')
    time.sleep(0.1)
    
    # 再次按下应该有警告但不会出错
    controller.press_key('w')
    time.sleep(0.1)
    
    # 清理
    controller.release_all_keys()
    controller.disconnect()
    
    print("✅ 错误处理测试完成")
    return True


def interactive_test():
    """交互式测试"""
    print("\n" + "=" * 50)
    print("测试 6: 交互式测试")
    print("=" * 50)
    
    controller = ArduinoKeyboardController()
    
    if not controller.connect():
        print("❌ 连接失败，跳过测试")
        return False
    
    print("进入交互模式...")
    print("输入指令:")
    print("  w/a/s/d - 按下对应按键")
    print("  W/A/S/D - 弹起对应按键")
    print("  r - 释放所有按键")
    print("  ? - 查询状态")
    print("  q - 退出")
    
    try:
        while True:
            command = input("\n请输入指令: ").strip()
            
            if command == 'q':
                break
            elif command in ['w', 'a', 's', 'd']:
                controller.press_key(command)
            elif command in ['W', 'A', 'S', 'D']:
                controller.release_key(command.lower())
            elif command == 'r':
                controller.release_all_keys()
            elif command == '?':
                status = controller.query_arduino_status()
                print(status)
            else:
                print("无效指令")
    
    except KeyboardInterrupt:
        print("\n用户中断")
    
    controller.release_all_keys()
    controller.disconnect()
    print("✅ 交互式测试结束")
    return True


def main():
    """主测试函数"""
    print("Arduino 键盘驱动完整测试套件")
    print("=" * 60)
    
    tests = [
        ("基本连接功能", test_basic_connection),
        ("单个按键功能", test_individual_keys),
        ("同时按下多个按键", test_simultaneous_keys),
        ("压力测试", test_stress_test),
        ("错误处理", test_error_handling),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ 测试 '{test_name}' 发生异常: {e}")
            results.append((test_name, False))
    
    # 显示测试结果
    print("\n" + "=" * 60)
    print("测试结果汇总")
    print("=" * 60)
    
    passed = 0
    for test_name, result in results:
        status = "✅ 通过" if result else "❌ 失败"
        print(f"{test_name:<20} {status}")
        if result:
            passed += 1
    
    print(f"\n总体结果: {passed}/{len(results)} 个测试通过")
    
    # 询问是否进行交互式测试
    if passed > 0:
        try:
            choice = input("\n是否进行交互式测试? (y/n): ").strip().lower()
            if choice == 'y':
                interactive_test()
        except KeyboardInterrupt:
            print("\n用户取消")
    
    print("\n测试完成！")


if __name__ == "__main__":
    main()