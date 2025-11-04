#!/usr/bin/env python3
"""
MSS Live Feed 测试脚本
使用MSS截图方法测试Live Feed显示效果
"""

import cv2
import numpy as np
import mss
import time
import threading
from queue import Queue, Empty
import sys
import os

# 添加项目路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config import *

class MSSLiveFeedTester:
    def __init__(self):
        """初始化MSS Live Feed测试器"""
        self.setup_enhanced_detection_config()
        self.frame_queue = Queue(maxsize=10)
        self.running = False
        self.capture_thread = None
        
    def setup_enhanced_detection_config(self):
        """设置增强检测模式配置"""
        # 增强检测配置
        self.base_capture_size = 320
        self.enhancement_multiplier = 2.0
        self.actual_capture_width = int(self.base_capture_size * self.enhancement_multiplier)
        self.actual_capture_height = int(self.base_capture_size * self.enhancement_multiplier)
        self.model_input_size = self.base_capture_size
        self.scale_factor = self.enhancement_multiplier
        
        print(f"[ENHANCED_DETECTION] 配置初始化:")
        print(f"  - 基础截取尺寸: {self.base_capture_size}x{self.base_capture_size}")
        print(f"  - 增强倍数: {self.enhancement_multiplier}")
        print(f"  - 实际截取区域尺寸: {self.actual_capture_width}x{self.actual_capture_height}")
        print(f"  - 模型输入尺寸: {self.model_input_size}x{self.model_input_size}")
        print(f"  - 缩放比例: {self.scale_factor:.2f}")
        
        # 计算屏幕中心区域
        with mss.mss() as sct:
            monitor = sct.monitors[1]  # 主显示器
            screen_width = monitor["width"]
            screen_height = monitor["height"]
            
        print(f"[ENHANCED_DETECTION] 屏幕分辨率: {screen_width}x{screen_height}")
        
        # 计算截取区域（屏幕中心）
        center_x = screen_width // 2
        center_y = screen_height // 2
        half_width = self.actual_capture_width // 2
        half_height = self.actual_capture_height // 2
        
        self.region = {
            "left": center_x - half_width,
            "top": center_y - half_height,
            "width": self.actual_capture_width,
            "height": self.actual_capture_height
        }
        
        print(f"[ENHANCED_DETECTION] 屏幕中心: ({center_x}, {center_y})")
        print(f"[ENHANCED_DETECTION] 截取区域: ({self.region['left']}, {self.region['top']}, {self.region['left'] + self.region['width']}, {self.region['top'] + self.region['height']})")
        print(f"[ENHANCED_DETECTION] 区域大小: {self.region['width']}x{self.region['height']}")
        
    def capture_frames(self):
        """多线程截图函数"""
        print("🎯 开始MSS截图线程...")
        
        # 在线程内创建MSS实例
        thread_mss = mss.mss()
        frame_count = 0
        
        try:
            while self.running:
                try:
                    # 使用线程专用的MSS实例截图
                    screenshot = thread_mss.grab(self.region)
                    
                    # 转换为numpy数组
                    frame = np.array(screenshot)
                    
                    # 转换颜色格式 (BGRA -> BGR)
                    if frame.shape[2] == 4:
                        frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)
                    
                    # 添加到队列
                    if not self.frame_queue.full():
                        self.frame_queue.put(frame)
                    
                    frame_count += 1
                    if frame_count % 100 == 0:
                        print(f"📸 已截取 {frame_count} 帧")
                    
                    # 控制帧率
                    time.sleep(1/60)  # 60 FPS
                    
                except Exception as e:
                    print(f"❌ 截图错误: {e}")
                    time.sleep(0.1)
        finally:
            # 清理线程专用的MSS实例
            thread_mss.close()
                
    def start_capture(self):
        """启动截图线程"""
        self.running = True
        self.capture_thread = threading.Thread(target=self.capture_frames, daemon=True)
        self.capture_thread.start()
        print("✅ MSS截图线程已启动")
        
    def stop_capture(self):
        """停止截图线程"""
        self.running = False
        if self.capture_thread:
            self.capture_thread.join(timeout=2)
        print("🛑 MSS截图线程已停止")
        
    def get_latest_frame(self):
        """获取最新帧"""
        try:
            # 清空队列，只保留最新帧
            latest_frame = None
            while not self.frame_queue.empty():
                try:
                    latest_frame = self.frame_queue.get_nowait()
                except Empty:
                    break
            return latest_frame
        except Exception as e:
            print(f"❌ 获取帧错误: {e}")
            return None
            
    def test_live_feed_display(self):
        """测试Live Feed显示效果"""
        print("\n🚀 MSS Live Feed 显示测试")
        print("=" * 60)
        
        # 启动截图
        self.start_capture()
        
        # 等待第一帧
        print("⏳ 等待第一帧...")
        time.sleep(1)
        
        try:
            frame_count = 0
            fps_counter = 0
            fps_start_time = time.time()
            
            while True:
                # 获取最新帧
                frame = self.get_latest_frame()
                
                if frame is not None:
                    frame_count += 1
                    fps_counter += 1
                    
                    # 保存测试帧
                    if frame_count == 1:
                        cv2.imwrite("mss_test_frame_original.png", frame)
                        print(f"💾 保存原始帧: mss_test_frame_original.png ({frame.shape})")
                    
                    # 模拟主程序的显示逻辑
                    display_img = frame.copy()
                    
                    # 增强检测模式下的显示尺寸调整
                    target_display_size = 640  # 增强检测模式显示尺寸
                    current_height, current_width = display_img.shape[:2]
                    
                    if current_width != target_display_size or current_height != target_display_size:
                        display_img = cv2.resize(display_img, (target_display_size, target_display_size))
                        
                    # 添加信息文本
                    info_text = [
                        f"Frame: {frame_count}",
                        f"Original: {current_width}x{current_height}",
                        f"Display: {display_img.shape[1]}x{display_img.shape[0]}",
                        f"MSS Live Feed Test"
                    ]
                    
                    y_offset = 30
                    for i, text in enumerate(info_text):
                        cv2.putText(display_img, text, (10, y_offset + i * 25), 
                                  cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                    
                    # 显示
                    cv2.imshow("MSS Live Feed Test", display_img)
                    
                    # 计算FPS
                    current_time = time.time()
                    if current_time - fps_start_time >= 1.0:
                        print(f"📊 FPS: {fps_counter}, 总帧数: {frame_count}")
                        fps_counter = 0
                        fps_start_time = current_time
                    
                    # 保存测试帧
                    if frame_count == 100:
                        cv2.imwrite("mss_test_frame_100.png", display_img)
                        print(f"💾 保存第100帧: mss_test_frame_100.png")
                
                # 检查退出
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q') or key == 27:  # 'q' 或 ESC
                    print("🛑 用户退出测试")
                    break
                    
        except KeyboardInterrupt:
            print("\n🛑 测试被中断")
        except Exception as e:
            print(f"❌ 测试错误: {e}")
        finally:
            # 清理
            self.stop_capture()
            cv2.destroyAllWindows()
            
    def run_test(self):
        """运行完整测试"""
        print("🚀 MSS Live Feed 测试器")
        print("=" * 60)
        
        try:
            # 测试MSS基本功能
            print("\n📸 测试MSS基本截图功能...")
            with mss.mss() as test_mss:
                test_screenshot = test_mss.grab(self.region)
                test_frame = np.array(test_screenshot)
                if test_frame.shape[2] == 4:
                    test_frame = cv2.cvtColor(test_frame, cv2.COLOR_BGRA2BGR)
            
            print(f"✅ MSS截图成功: {test_frame.shape}")
            cv2.imwrite("mss_test_basic.png", test_frame)
            print("💾 保存基础测试截图: mss_test_basic.png")
            
            # 运行Live Feed测试
            print("\n🎬 开始Live Feed显示测试...")
            print("按 'q' 或 ESC 退出测试")
            self.test_live_feed_display()
            
        except Exception as e:
            print(f"❌ 测试失败: {e}")
            import traceback
            traceback.print_exc()

def main():
    """主函数"""
    tester = MSSLiveFeedTester()
    tester.run_test()

if __name__ == "__main__":
    main()