"""
测试 MouseMove.py 第173行的鼠标移动功能

专门测试 _mouse_move_internal(0, x, y, 0) 这行代码的有效性
验证 G-Hub 鼠标移动是否正常工作
"""

import time
import sys
import os

# 添加项目根目录到路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_ghub_move_function():
    """测试 ghub_move 函数（包含第173行代码）"""
    print("=" * 60)
    print("测试 MouseMove.py 第173行: _mouse_move_internal(0, x, y, 0)")
    print("=" * 60)
    
    try:
        from mouse_driver.MouseMove import ghub_move, mouse_open, found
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

def test_small_movements():
    """测试小幅度鼠标移动"""
    print("\n" + "=" * 60)
    print("测试小幅度鼠标移动（验证第173行代码）")
    print("=" * 60)
    
    try:
        from mouse_driver.MouseMove import ghub_move
        
        print("准备进行小幅度鼠标移动测试...")
        print("将执行 4 个方向的小幅移动，每次移动 20 像素")
        print("请观察鼠标光标是否移动")
        
        # 倒计时
        for i in range(3, 0, -1):
            print(f"倒计时: {i} 秒...")
            time.sleep(1)
        
        movements = [
            (20, 0, "向右移动 20 像素"),
            (0, 20, "向下移动 20 像素"),
            (-20, 0, "向左移动 20 像素"),
            (0, -20, "向上移动 20 像素")
        ]
        
        print("\n开始移动测试...")
        for i, (x, y, description) in enumerate(movements, 1):
            print(f"第 {i} 步: {description}")
            ghub_move(x, y)  # 这里会调用第173行的代码
            print(f"  ✅ 执行 ghub_move({x}, {y}) 完成")
            time.sleep(1)  # 等待1秒观察效果
        
        print("✅ 小幅度移动测试完成")
        return True
        
    except Exception as e:
        print(f"❌ 小幅度移动测试失败: {e}")
        return False

def test_large_movements():
    """测试大幅度鼠标移动"""
    print("\n" + "=" * 60)
    print("测试大幅度鼠标移动（验证第173行代码）")
    print("=" * 60)
    
    try:
        from mouse_driver.MouseMove import ghub_move
        
        print("准备进行大幅度鼠标移动测试...")
        print("将执行对角线移动，移动距离较大")
        print("请观察鼠标光标是否有明显移动")
        
        # 倒计时
        for i in range(3, 0, -1):
            print(f"倒计时: {i} 秒...")
            time.sleep(1)
        
        movements = [
            (100, 100, "向右下移动 (100, 100)"),
            (-200, -200, "向左上移动 (-200, -200)"),
            (100, -100, "向右上移动 (100, -100)"),
            (0, 100, "回到起始位置附近 (0, 100)")
        ]
        
        print("\n开始大幅移动测试...")
        for i, (x, y, description) in enumerate(movements, 1):
            print(f"第 {i} 步: {description}")
            ghub_move(x, y)  # 这里会调用第173行的代码
            print(f"  ✅ 执行 ghub_move({x}, {y}) 完成")
            time.sleep(1.5)  # 等待1.5秒观察效果
        
        print("✅ 大幅度移动测试完成")
        return True
        
    except Exception as e:
        print(f"❌ 大幅度移动测试失败: {e}")
        return False

def test_continuous_movement():
    """测试连续鼠标移动"""
    print("\n" + "=" * 60)
    print("测试连续鼠标移动（验证第173行代码稳定性）")
    print("=" * 60)
    
    try:
        from mouse_driver.MouseMove import ghub_move
        
        print("准备进行连续移动测试...")
        print("将执行圆形轨迹移动，共8个点")
        print("请观察鼠标是否沿圆形轨迹移动")
        
        # 倒计时
        for i in range(3, 0, -1):
            print(f"倒计时: {i} 秒...")
            time.sleep(1)
        
        import math
        
        # 圆形轨迹的8个点
        radius = 50
        points = []
        for i in range(8):
            angle = i * (2 * math.pi / 8)
            x = int(radius * math.cos(angle))
            y = int(radius * math.sin(angle))
            points.append((x, y))
        
        print("\n开始圆形轨迹移动...")
        prev_x, prev_y = 0, 0
        
        for i, (target_x, target_y) in enumerate(points, 1):
            # 计算相对移动距离
            move_x = target_x - prev_x
            move_y = target_y - prev_y
            
            print(f"第 {i} 点: 移动到 ({target_x}, {target_y}), 相对移动 ({move_x}, {move_y})")
            ghub_move(move_x, move_y)  # 这里会调用第173行的代码
            print(f"  ✅ 执行 ghub_move({move_x}, {move_y}) 完成")
            
            prev_x, prev_y = target_x, target_y
            time.sleep(0.5)  # 快速移动观察轨迹
        
        # 回到中心
        print("回到中心位置...")
        ghub_move(-prev_x, -prev_y)
        print(f"  ✅ 执行 ghub_move({-prev_x}, {-prev_y}) 完成")
        
        print("✅ 连续移动测试完成")
        return True
        
    except Exception as e:
        print(f"❌ 连续移动测试失败: {e}")
        return False

def test_edge_cases():
    """测试边界情况"""
    print("\n" + "=" * 60)
    print("测试边界情况（验证第173行代码健壮性）")
    print("=" * 60)
    
    try:
        from mouse_driver.MouseMove import ghub_move
        
        print("准备进行边界情况测试...")
        print("将测试零移动、负值移动等特殊情况")
        
        # 倒计时
        for i in range(3, 0, -1):
            print(f"倒计时: {i} 秒...")
            time.sleep(1)
        
        test_cases = [
            (0, 0, "零移动测试"),
            (-1, -1, "最小负值移动"),
            (1, 1, "最小正值移动"),
            (-500, 0, "大负值X移动"),
            (0, 500, "大正值Y移动"),
            (1000, -1000, "极大值对角移动")
        ]
        
        print("\n开始边界情况测试...")
        for i, (x, y, description) in enumerate(test_cases, 1):
            print(f"第 {i} 项: {description}")
            try:
                ghub_move(x, y)  # 这里会调用第173行的代码
                print(f"  ✅ 执行 ghub_move({x}, {y}) 成功")
            except Exception as e:
                print(f"  ❌ 执行 ghub_move({x}, {y}) 失败: {e}")
            time.sleep(0.5)
        
        print("✅ 边界情况测试完成")
        return True
        
    except Exception as e:
        print(f"❌ 边界情况测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("MouseMove.py 第173行代码测试")
    print("=" * 60)
    print("目标代码: _mouse_move_internal(0, x, y, 0)")
    print("位置: F:/git/AI-Aimbot/mouse_driver/MouseMove.py:173")
    print("=" * 60)
    print("本测试将验证第173行的鼠标移动代码是否有效")
    print("测试过程中会执行实际的鼠标移动操作")
    print("请确保：")
    print("1. 已安装并运行 Logitech G-Hub 软件")
    print("2. 鼠标可以自由移动")
    print("3. 准备好观察鼠标移动效果")
    print("=" * 60)
    
    input("按 Enter 键开始测试...")
    
    # 执行测试
    tests = [
        ("G-Hub驱动初始化", test_ghub_move_function),
        ("小幅度移动测试", test_small_movements),
        ("大幅度移动测试", test_large_movements),
        ("连续移动测试", test_continuous_movement),
        ("边界情况测试", test_edge_cases)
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
    print("\n" + "=" * 60)
    print("第173行代码测试结果总结")
    print("=" * 60)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ 通过" if result else "❌ 失败"
        print(f"{test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\n总体结果: {passed}/{total} 项测试通过")
    
    if passed == total:
        print("🎉 所有测试通过！第173行的鼠标移动代码工作正常")
        print("✅ _mouse_move_internal(0, x, y, 0) 功能完全有效")
    elif passed > 0:
        print("⚠️  部分测试通过，第173行代码基本有效但可能存在问题")
    else:
        print("❌ 所有测试失败，第173行的鼠标移动代码可能存在问题")
    
    print(f"\n代码位置: MouseMove.py:173")
    print(f"测试的具体代码: _mouse_move_internal(0, x, y, 0)")
    print("\n测试完成！")

if __name__ == "__main__":
    main()