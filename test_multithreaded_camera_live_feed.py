#!/usr/bin/env python3
"""
多线程相机Live Feed测试脚本
测试多线程截图系统和Live Feed显示效果
"""

import cv2
import numpy as np
import time
import sys
import os
import threading
import queue
from typing import Optional

# 添加项目路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from enhanced_detection_config import EnhancedDetectionConfig
from high_performance_screenshot_system import HighPerformanceScreenshotSystem
from enhanced_multi_threaded_processor import EnhancedMultiThreadedAIProcessor

def test_multithreaded_camera_live_feed():
    """测试多线程相机Live Feed"""
    print("🚀 多线程相机Live Feed测试")
    print("=" * 60)
    
    # 初始化增强检测配置
    enhanced_config = EnhancedDetectionConfig()
    
    # 获取截图区域
    region = enhanced_config.get_capture_region()
    left, top, right, bottom = region
    region_width = right - left
    region_height = bottom - top
    
    print(f"📸 截图区域配置:")
    print(f"  区域坐标: {region}")
    print(f"  区域大小: {region_width}x{region_height}")
    
    # 创建高性能截图系统
    print(f"\n🎯 创建高性能截图系统...")
    try:
        high_perf_screenshot = HighPerformanceScreenshotSystem()
        
        # 启动截图系统
        if high_perf_screenshot.start(region):
            print("✅ 高性能截图系统启动成功")
        else:
            print("❌ 高性能截图系统启动失败")
            return
            
    except Exception as e:
        print(f"❌ 创建高性能截图系统失败: {e}")
        return
    
    # 创建多线程AI处理器（用于帧时间顺序管理）
    print(f"\n🧠 创建多线程AI处理器...")
    try:
        ai_processor = EnhancedMultiThreadedAIProcessor(
            model_path="yolov5s320Half.onnx",
            device="cpu",  # 使用CPU避免ONNX数据类型问题
            num_threads=2
        )
        print("✅ 多线程AI处理器创建成功")
    except Exception as e:
        print(f"❌ 创建多线程AI处理器失败: {e}")
        ai_processor = None
    
    # Live Feed显示测试
    print(f"\n🖥️ 开始Live Feed显示测试...")
    
    frame_count = 0
    start_time = time.time()
    last_fps_time = start_time
    fps_counter = 0
    
    try:
        while True:
            # 获取截图
            screenshot = high_perf_screenshot.get_latest_frame()
            if screenshot is None:
                print("⚠️ 无法获取截图")
                time.sleep(0.01)
                continue
            
            frame_count += 1
            fps_counter += 1
            
            # 创建显示图像
            display_img = screenshot.copy()
            
            # 检查图像属性
            if frame_count <= 5:  # 只在前5帧打印详细信息
                print(f"\n--- 第 {frame_count} 帧 ---")
                print(f"原始截图尺寸: {screenshot.shape}")
                mean_color = np.mean(screenshot, axis=(0, 1))
                print(f"平均颜色 (BGR): {mean_color}")
                
                # 检查是否为黑色图像
                if np.all(mean_color < 10):
                    print("⚠️ 警告：图像几乎全黑")
                else:
                    print("✅ 图像内容正常")
            
            # 添加信息到显示图像
            current_time = time.time()
            
            # 计算FPS
            if current_time - last_fps_time >= 1.0:
                fps = fps_counter / (current_time - last_fps_time)
                fps_counter = 0
                last_fps_time = current_time
            else:
                fps = 0
            
            # 添加文字信息
            cv2.putText(display_img, f"Frame: {frame_count}", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.putText(display_img, f"FPS: {fps:.1f}", (10, 60), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.putText(display_img, f"Size: {display_img.shape[1]}x{display_img.shape[0]}", (10, 90), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.putText(display_img, f"Region: {region_width}x{region_height}", (10, 120), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            
            # 添加中心十字
            center_x, center_y = display_img.shape[1] // 2, display_img.shape[0] // 2
            cv2.line(display_img, (center_x - 20, center_y), (center_x + 20, center_y), (0, 0, 255), 2)
            cv2.line(display_img, (center_x, center_y - 20), (center_x, center_y + 20), (0, 0, 255), 2)
            
            # 显示逻辑（模拟主程序）
            display_height, display_width = display_img.shape[:2]
            target_display_size = enhanced_config.CAPTURE_SIZE  # 640
            
            if display_height != target_display_size or display_width != target_display_size:
                display_img_resized = cv2.resize(display_img, (target_display_size, target_display_size), 
                                               interpolation=cv2.INTER_LINEAR)
                cv2.imshow('Multithreaded Live Feed - Resized', display_img_resized)
                
                if frame_count <= 3:
                    print(f"缩放显示: {display_width}x{display_height} -> {target_display_size}x{target_display_size}")
            else:
                cv2.imshow('Multithreaded Live Feed - Direct', display_img)
                
                if frame_count <= 3:
                    print(f"直接显示: {display_width}x{display_height}")
            
            # 如果有AI处理器，测试帧时间顺序
            if ai_processor and frame_count % 10 == 0:  # 每10帧测试一次
                try:
                    # 提交帧到AI处理器（测试帧时间顺序管理）
                    ai_processor.submit_frame(screenshot)
                    
                    # 获取统计信息
                    stats = ai_processor.get_stats()
                    if stats:
                        print(f"AI处理器统计: 处理帧数={stats.get('frames_processed', 0)}, "
                              f"丢弃帧数={stats.get('frames_discarded', 0)}")
                except Exception as e:
                    print(f"AI处理器测试错误: {e}")
            
            # 检查退出键
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                print("\n用户按下 'q' 键，退出测试")
                break
            elif key == ord('s'):
                # 保存当前帧
                timestamp = int(time.time())
                filename = f"multithreaded_frame_{timestamp}.png"
                cv2.imwrite(filename, display_img)
                print(f"✅ 保存帧: {filename}")
            
            # 限制帧率避免过度占用CPU
            time.sleep(0.01)  # 约100 FPS
            
            # 测试时间限制
            if current_time - start_time > 30:  # 30秒后自动退出
                print(f"\n测试时间到达30秒，自动退出")
                break
                
    except KeyboardInterrupt:
        print(f"\n用户中断测试")
    except Exception as e:
        print(f"\n❌ 测试过程中出错: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        # 清理资源
        print(f"\n🧹 清理资源...")
        
        cv2.destroyAllWindows()
        
        if high_perf_screenshot:
            high_perf_screenshot.stop()
            print("✅ 高性能截图系统已停止")
        
        if ai_processor:
            ai_processor.stop()
            print("✅ 多线程AI处理器已停止")
        
        # 显示测试总结
        total_time = time.time() - start_time
        avg_fps = frame_count / total_time if total_time > 0 else 0
        
        print(f"\n📊 测试总结:")
        print(f"  总帧数: {frame_count}")
        print(f"  测试时长: {total_time:.2f}秒")
        print(f"  平均FPS: {avg_fps:.2f}")
        print(f"  截图区域: {region_width}x{region_height}")
        
        if frame_count > 0:
            print(f"\n✅ 多线程相机Live Feed测试完成！")
            print(f"📋 结论:")
            print(f"1. 如果Live Feed显示清晰且居中，说明截图区域配置正确")
            print(f"2. 如果显示模糊，可能是缩放导致的")
            print(f"3. 如果显示位置不对，说明截图区域计算有问题")
            print(f"4. 按 's' 键可以保存当前帧用于分析")
        else:
            print(f"❌ 测试失败：未能获取任何有效帧")

if __name__ == "__main__":
    test_multithreaded_camera_live_feed()