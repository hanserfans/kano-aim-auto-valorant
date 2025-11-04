"""
测试平滑移动集成效果
验证main_onnx.py中的平滑移动功能
"""

import sys
import time

# 导入main_onnx中的移动函数
try:
    from main_onnx import move_mouse, move_mouse_direct, ARDUINO_AVAILABLE, GHUB_AVAILABLE
    print("[SUCCESS] 成功导入main_onnx移动函数")
    print(f"[INFO] Arduino可用: {ARDUINO_AVAILABLE}")
    print(f"[INFO] G-Hub可用: {GHUB_AVAILABLE}")
except ImportError as e:
    print(f"[ERROR] 导入失败: {e}")
    sys.exit(1)


def test_movement_comparison():
    """对比测试直接移动和平滑移动"""
    
    test_cases = [
        (10, 5, "小距离移动"),
        (30, -20, "中等距离移动"),
        (80, 60, "大距离移动"),
        (-100, -75, "大距离负向移动")
    ]
    
    for x, y, description in test_cases:
        print(f"\n{'='*50}")
        print(f"测试案例: {description} - 目标: ({x}, {y})")
        print(f"{'='*50}")
        
        # 测试直接移动
        print(f"\n--- 直接移动模式 ---")
        start_time = time.time()
        success_direct = move_mouse(x, y, use_smooth=False)
        direct_time = time.time() - start_time
        print(f"直接移动结果: {'成功' if success_direct else '失败'}")
        print(f"直接移动耗时: {direct_time:.3f}秒")
        
        # 等待一下
        time.sleep(0.5)
        
        # 测试平滑移动
        print(f"\n--- 平滑移动模式 ---")
        start_time = time.time()
        success_smooth = move_mouse(x, y, use_smooth=True)
        smooth_time = time.time() - start_time
        print(f"平滑移动结果: {'成功' if success_smooth else '失败'}")
        print(f"平滑移动耗时: {smooth_time:.3f}秒")
        
        # 等待下一个测试
        time.sleep(1.0)


def test_smooth_movement_only():
    """仅测试平滑移动功能"""
    
    print("\n" + "="*60)
    print("平滑移动功能测试")
    print("="*60)
    
    test_movements = [
        (15, 10),    # 小移动
        (45, -30),   # 中等移动
        (90, 70),    # 大移动
        (-80, -60),  # 大负向移动
        (120, -90),  # 很大移动
    ]
    
    for i, (x, y) in enumerate(test_movements, 1):
        print(f"\n--- 测试 {i}/{len(test_movements)}: 移动到 ({x}, {y}) ---")
        
        start_time = time.time()
        success = move_mouse(x, y, use_smooth=True)
        elapsed_time = time.time() - start_time
        
        print(f"移动结果: {'✓ 成功' if success else '✗ 失败'}")
        print(f"耗时: {elapsed_time:.3f}秒")
        
        # 测试间隔
        if i < len(test_movements):
            time.sleep(0.8)


def test_performance_impact():
    """测试性能影响"""
    
    print("\n" + "="*60)
    print("性能影响测试")
    print("="*60)
    
    # 测试参数
    test_distance = (50, 40)
    test_count = 5
    
    # 测试直接移动性能
    print(f"\n--- 直接移动性能测试 (执行{test_count}次) ---")
    direct_times = []
    
    for i in range(test_count):
        start_time = time.time()
        move_mouse(test_distance[0], test_distance[1], use_smooth=False)
        elapsed = time.time() - start_time
        direct_times.append(elapsed)
        print(f"第{i+1}次: {elapsed:.3f}秒")
        time.sleep(0.2)
    
    avg_direct = sum(direct_times) / len(direct_times)
    print(f"直接移动平均耗时: {avg_direct:.3f}秒")
    
    # 测试平滑移动性能
    print(f"\n--- 平滑移动性能测试 (执行{test_count}次) ---")
    smooth_times = []
    
    for i in range(test_count):
        start_time = time.time()
        move_mouse(test_distance[0], test_distance[1], use_smooth=True)
        elapsed = time.time() - start_time
        smooth_times.append(elapsed)
        print(f"第{i+1}次: {elapsed:.3f}秒")
        time.sleep(0.2)
    
    avg_smooth = sum(smooth_times) / len(smooth_times)
    print(f"平滑移动平均耗时: {avg_smooth:.3f}秒")
    
    # 性能对比
    print(f"\n--- 性能对比 ---")
    print(f"直接移动平均: {avg_direct:.3f}秒")
    print(f"平滑移动平均: {avg_smooth:.3f}秒")
    print(f"性能差异: {((avg_smooth - avg_direct) / avg_direct * 100):.1f}%")


def main():
    """主测试函数"""
    
    print("开始测试平滑移动集成效果...")
    print(f"当前时间: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    
    try:
        # 选择测试模式
        print("\n请选择测试模式:")
        print("1. 对比测试 (直接移动 vs 平滑移动)")
        print("2. 平滑移动功能测试")
        print("3. 性能影响测试")
        print("4. 全部测试")
        
        choice = input("\n请输入选择 (1-4): ").strip()
        
        if choice == "1":
            test_movement_comparison()
        elif choice == "2":
            test_smooth_movement_only()
        elif choice == "3":
            test_performance_impact()
        elif choice == "4":
            test_movement_comparison()
            test_smooth_movement_only()
            test_performance_impact()
        else:
            print("无效选择，执行默认测试...")
            test_smooth_movement_only()
            
    except KeyboardInterrupt:
        print("\n\n[INFO] 测试被用户中断")
    except Exception as e:
        print(f"\n[ERROR] 测试过程中发生错误: {e}")
        import traceback
        traceback.print_exc()
    
    print("\n测试完成!")


if __name__ == "__main__":
    main()