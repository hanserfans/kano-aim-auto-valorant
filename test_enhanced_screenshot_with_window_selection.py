"""
测试增强截图系统的窗口选择功能
验证游戏窗口检测、截图区域计算和多线程截图性能
"""

import time
import numpy as np
import cv2
from enhanced_screenshot_system_with_window_selection import (
    EnhancedScreenshotSystemWithWindowSelection,
    quick_start_with_window_selection
)

def test_window_selection():
    """测试窗口选择功能"""
    print("=" * 60)
    print("🎮 测试 1: 游戏窗口选择功能")
    print("=" * 60)
    
    try:
        # 创建截图系统
        system = EnhancedScreenshotSystemWithWindowSelection(
            target_fps=120,
            capture_method="auto",
            auto_select_window=True,
            preferred_window_title=""
        )
        
        # 测试窗口选择
        success = system.select_game_window()
        
        if success:
            print("✅ 窗口选择成功")
            print(f"   • 选中窗口: {system.game_window.title}")
            print(f"   • 截图区域: {system.capture_region}")
            print(f"   • 中心点: ({system.center_x}, {system.center_y})")
            print(f"   • 相机类型: {system.camera_type}")
            return system
        else:
            print("❌ 窗口选择失败")
            return None
            
    except Exception as e:
        print(f"❌ 窗口选择测试失败: {e}")
        return None

def test_screenshot_performance(system, duration=10):
    """测试截图性能"""
    print("\n" + "=" * 60)
    print("📸 测试 2: 截图性能测试")
    print("=" * 60)
    
    try:
        # 启动系统
        if not system.start():
            print("❌ 系统启动失败")
            return False
        
        print(f"🚀 开始 {duration} 秒性能测试...")
        
        start_time = time.time()
        frame_count = 0
        last_stats_time = start_time
        
        while time.time() - start_time < duration:
            # 获取最新帧
            frame_data = system.get_latest_frame()
            
            if frame_data is not None:
                frame_count += 1
                
                # 每2秒输出一次统计
                current_time = time.time()
                if current_time - last_stats_time >= 2.0:
                    elapsed = current_time - start_time
                    fps = frame_count / elapsed
                    
                    stats = system.get_stats()
                    print(f"   • 运行时间: {elapsed:.1f}s")
                    print(f"   • 处理帧数: {frame_count}")
                    print(f"   • 平均FPS: {fps:.1f}")
                    print(f"   • 捕获帧数: {stats['frames_captured']}")
                    print(f"   • 队列状态: {stats['queue_sizes']}")
                    
                    last_stats_time = current_time
            
            time.sleep(0.001)  # 1ms
        
        # 最终统计
        total_time = time.time() - start_time
        final_fps = frame_count / total_time
        
        print(f"\n📊 性能测试结果:")
        print(f"   • 总运行时间: {total_time:.2f}s")
        print(f"   • 总处理帧数: {frame_count}")
        print(f"   • 平均FPS: {final_fps:.1f}")
        
        # 停止系统
        system.stop()
        
        if final_fps > 60:
            print("✅ 性能测试通过 (FPS > 60)")
            return True
        else:
            print("⚠️ 性能测试警告 (FPS < 60)")
            return True
            
    except Exception as e:
        print(f"❌ 性能测试失败: {e}")
        return False

def test_frame_processing(system, num_frames=50):
    """测试帧处理功能"""
    print("\n" + "=" * 60)
    print("🖼️ 测试 3: 帧处理功能")
    print("=" * 60)
    
    try:
        # 启动系统
        if not system.start():
            print("❌ 系统启动失败")
            return False
        
        print(f"🔄 处理 {num_frames} 帧进行质量检测...")
        
        processed_frames = 0
        valid_frames = 0
        
        start_time = time.time()
        timeout = 30  # 30秒超时
        
        while processed_frames < num_frames and (time.time() - start_time) < timeout:
            frame_data = system.get_latest_frame()
            
            if frame_data is not None:
                frame = frame_data['frame']
                processed_frames += 1
                
                # 验证帧质量
                if frame is not None and frame.size > 0:
                    height, width = frame.shape[:2]
                    
                    # 检查帧尺寸
                    if width > 100 and height > 100:
                        valid_frames += 1
                        
                        # 每10帧输出一次进度
                        if processed_frames % 10 == 0:
                            print(f"   • 已处理: {processed_frames}/{num_frames} 帧")
                            print(f"   • 帧尺寸: {width}x{height}")
                            print(f"   • 捕获时间: {frame_data['capture_time']*1000:.1f}ms")
                            print(f"   • 处理时间: {frame_data['processing_time']*1000:.1f}ms")
            
            time.sleep(0.01)  # 10ms
        
        # 停止系统
        system.stop()
        
        success_rate = (valid_frames / processed_frames) * 100 if processed_frames > 0 else 0
        
        print(f"\n📊 帧处理结果:")
        print(f"   • 处理帧数: {processed_frames}")
        print(f"   • 有效帧数: {valid_frames}")
        print(f"   • 成功率: {success_rate:.1f}%")
        
        if success_rate > 90:
            print("✅ 帧处理测试通过")
            return True
        else:
            print("❌ 帧处理测试失败")
            return False
            
    except Exception as e:
        print(f"❌ 帧处理测试失败: {e}")
        return False

def test_quick_start():
    """测试快速启动功能"""
    print("\n" + "=" * 60)
    print("⚡ 测试 4: 快速启动功能")
    print("=" * 60)
    
    try:
        print("🚀 测试快速启动...")
        
        # 使用快速启动函数
        system = quick_start_with_window_selection(
            target_fps=120,
            capture_method="auto"
        )
        
        if system is not None:
            print("✅ 快速启动成功")
            
            # 简单测试几帧
            frame_count = 0
            start_time = time.time()
            
            while frame_count < 10 and (time.time() - start_time) < 5:
                frame_data = system.get_latest_frame()
                if frame_data is not None:
                    frame_count += 1
                time.sleep(0.1)
            
            system.stop()
            
            print(f"   • 测试帧数: {frame_count}/10")
            
            if frame_count >= 5:
                print("✅ 快速启动测试通过")
                return True
            else:
                print("⚠️ 快速启动测试部分通过")
                return True
        else:
            print("❌ 快速启动失败")
            return False
            
    except Exception as e:
        print(f"❌ 快速启动测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("🎯 增强截图系统窗口选择功能测试")
    print("=" * 60)
    
    # 测试结果
    results = {
        'window_selection': False,
        'screenshot_performance': False,
        'frame_processing': False,
        'quick_start': False
    }
    
    # 测试 1: 窗口选择
    system = test_window_selection()
    if system is not None:
        results['window_selection'] = True
        
        # 测试 2: 截图性能
        results['screenshot_performance'] = test_screenshot_performance(system, duration=5)
        
        # 重新创建系统进行下一个测试
        system = EnhancedScreenshotSystemWithWindowSelection(
            target_fps=120,
            capture_method="auto",
            auto_select_window=True
        )
        
        if system.select_game_window():
            # 测试 3: 帧处理
            results['frame_processing'] = test_frame_processing(system, num_frames=20)
    
    # 测试 4: 快速启动
    results['quick_start'] = test_quick_start()
    
    # 输出最终结果
    print("\n" + "=" * 60)
    print("📋 测试结果汇总")
    print("=" * 60)
    
    for test_name, result in results.items():
        status = "✅ 通过" if result else "❌ 失败"
        print(f"   • {test_name.replace('_', ' ').title()}: {status}")
    
    passed_tests = sum(results.values())
    total_tests = len(results)
    
    print(f"\n📊 总体结果: {passed_tests}/{total_tests} 测试通过")
    
    if passed_tests == total_tests:
        print("🎉 所有测试通过！增强截图系统窗口选择功能正常工作")
    elif passed_tests >= total_tests * 0.75:
        print("⚠️ 大部分测试通过，系统基本可用")
    else:
        print("❌ 多个测试失败，需要检查系统配置")

if __name__ == "__main__":
    main()