#!/usr/bin/env python3
"""
测试screenshot_optimizer使用MSS的效果
验证Live Feed显示问题的根本原因
"""

import cv2
import numpy as np
import time
import sys
import os

# 添加项目路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config import *
from screenshot_optimizer import ScreenshotOptimizer

class ScreenshotOptimizerMSSTest:
    def __init__(self):
        """初始化测试器"""
        self.setup_enhanced_detection_config()
        self.screenshot_optimizer = None
        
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
        import mss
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
        
        self.region = (
            center_x - half_width,
            center_y - half_height,
            center_x + half_width,
            center_y + half_height
        )
        
        print(f"[ENHANCED_DETECTION] 屏幕中心: ({center_x}, {center_y})")
        print(f"[ENHANCED_DETECTION] 截取区域: {self.region}")
        print(f"[ENHANCED_DETECTION] 区域大小: {self.actual_capture_width}x{self.actual_capture_height}")
        
    def create_mss_camera(self):
        """创建MSS相机（模拟gameSelection的逻辑）"""
        import mss
        import threading
        
        class MSSCamera:
            def __init__(self, region):
                self.region = {"top": region[1], "left": region[0], 
                              "width": region[2] - region[0], "height": region[3] - region[1]}
                self.is_capturing = False
                # 使用线程本地存储来避免线程安全问题
                self._local = threading.local()
            
            def _get_sct(self):
                """获取线程本地的mss实例"""
                if not hasattr(self._local, 'sct'):
                    self._local.sct = mss.mss()
                return self._local.sct
            
            def start(self, fps=60, video_mode=True):
                self.is_capturing = True
                print(f"[SUCCESS] 使用 mss 进行屏幕捕获，区域: {self.region}")
            
            def get_latest_frame(self):
                if not self.is_capturing:
                    return None
                try:
                    # 每次都获取线程本地的mss实例
                    sct = self._get_sct()
                    screenshot = sct.grab(self.region)
                    # 转换为numpy数组，格式为BGRA
                    frame = np.array(screenshot)
                    return frame
                except Exception as e:
                    print(f"[ERROR] mss截图失败: {e}")
                    return None
            
            def stop(self):
                self.is_capturing = False
                # 清理线程本地的mss实例
                if hasattr(self._local, 'sct'):
                    try:
                        self._local.sct.close()
                    except:
                        pass
                    delattr(self._local, 'sct')
            
            def release(self):
                self.stop()
        
        return MSSCamera(self.region)
        
    def test_screenshot_optimizer_with_mss(self):
        """测试screenshot_optimizer使用MSS的效果"""
        print("\n🚀 测试screenshot_optimizer使用MSS")
        print("=" * 60)
        
        try:
            # 创建MSS相机
            camera = self.create_mss_camera()
            camera.start()
            
            # 创建screenshot_optimizer
            self.screenshot_optimizer = ScreenshotOptimizer(
                camera=camera,
                camera_type="mss"
            )
            
            # 启用异步捕获
            self.screenshot_optimizer.enable_async_capture()
            
            print("✅ screenshot_optimizer 初始化成功")
            
            # 测试获取帧
            frame_count = 0
            fps_counter = 0
            fps_start_time = time.time()
            
            print("\n📸 开始测试帧获取...")
            print("按 'q' 或 ESC 退出测试")
            
            while True:
                # 使用screenshot_optimizer获取帧
                frame = self.screenshot_optimizer.get_optimized_frame()
                
                if frame is not None:
                    frame_count += 1
                    fps_counter += 1
                    
                    # 处理BGRA格式
                    if frame.shape[2] == 4:
                        frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)
                    
                    # 保存测试帧
                    if frame_count == 1:
                        cv2.imwrite("optimizer_mss_frame_original.png", frame)
                        print(f"💾 保存原始帧: optimizer_mss_frame_original.png ({frame.shape})")
                    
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
                        f"ScreenshotOptimizer + MSS Test"
                    ]
                    
                    y_offset = 30
                    for i, text in enumerate(info_text):
                        cv2.putText(display_img, text, (10, y_offset + i * 25), 
                                  cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                    
                    # 显示
                    cv2.imshow("ScreenshotOptimizer MSS Test", display_img)
                    
                    # 计算FPS
                    current_time = time.time()
                    if current_time - fps_start_time >= 1.0:
                        print(f"📊 FPS: {fps_counter}, 总帧数: {frame_count}")
                        fps_counter = 0
                        fps_start_time = current_time
                    
                    # 保存测试帧
                    if frame_count == 100:
                        cv2.imwrite("optimizer_mss_frame_100.png", display_img)
                        print(f"💾 保存第100帧: optimizer_mss_frame_100.png")
                
                # 检查退出
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q') or key == 27:  # 'q' 或 ESC
                    print("🛑 用户退出测试")
                    break
                    
        except KeyboardInterrupt:
            print("\n🛑 测试被中断")
        except Exception as e:
            print(f"❌ 测试错误: {e}")
            import traceback
            traceback.print_exc()
        finally:
            # 清理
            if self.screenshot_optimizer:
                self.screenshot_optimizer.stop()
            if 'camera' in locals():
                camera.stop()
            cv2.destroyAllWindows()
            
    def compare_with_direct_mss(self):
        """对比直接MSS和通过screenshot_optimizer的效果"""
        print("\n🔍 对比测试：直接MSS vs screenshot_optimizer")
        print("=" * 60)
        
        import mss
        
        try:
            # 直接MSS测试
            print("📸 直接MSS截图...")
            mss_region = {
                "left": self.region[0],
                "top": self.region[1], 
                "width": self.region[2] - self.region[0],
                "height": self.region[3] - self.region[1]
            }
            
            with mss.mss() as sct:
                direct_screenshot = sct.grab(mss_region)
                direct_frame = np.array(direct_screenshot)
                if direct_frame.shape[2] == 4:
                    direct_frame = cv2.cvtColor(direct_frame, cv2.COLOR_BGRA2BGR)
            
            cv2.imwrite("direct_mss_test.png", direct_frame)
            print(f"💾 直接MSS截图: direct_mss_test.png ({direct_frame.shape})")
            
            # screenshot_optimizer测试
            print("📸 screenshot_optimizer截图...")
            camera = self.create_mss_camera()
            camera.start()
            
            optimizer = ScreenshotOptimizer(
                camera=camera,
                camera_type="mss"
            )
            
            optimizer_frame = optimizer.get_optimized_frame()
            if optimizer_frame is not None:
                if optimizer_frame.shape[2] == 4:
                    optimizer_frame = cv2.cvtColor(optimizer_frame, cv2.COLOR_BGRA2BGR)
                cv2.imwrite("optimizer_mss_test.png", optimizer_frame)
                print(f"💾 optimizer截图: optimizer_mss_test.png ({optimizer_frame.shape})")
                
                # 对比两个图像
                if direct_frame.shape == optimizer_frame.shape:
                    diff = cv2.absdiff(direct_frame, optimizer_frame)
                    diff_sum = np.sum(diff)
                    print(f"📊 图像差异总和: {diff_sum}")
                    if diff_sum == 0:
                        print("✅ 两种方法获取的图像完全一致")
                    else:
                        print("⚠️ 两种方法获取的图像存在差异")
                        cv2.imwrite("mss_comparison_diff.png", diff)
                        print("💾 差异图像: mss_comparison_diff.png")
                else:
                    print(f"⚠️ 图像尺寸不一致: 直接MSS {direct_frame.shape} vs optimizer {optimizer_frame.shape}")
            
            optimizer.stop()
            camera.stop()
            
        except Exception as e:
            print(f"❌ 对比测试错误: {e}")
            import traceback
            traceback.print_exc()
            
    def run_test(self):
        """运行完整测试"""
        print("🚀 screenshot_optimizer MSS 测试器")
        print("=" * 60)
        
        # 对比测试
        self.compare_with_direct_mss()
        
        # Live Feed测试
        print("\n🎬 开始Live Feed测试...")
        print("按 'q' 或 ESC 退出测试")
        self.test_screenshot_optimizer_with_mss()

def main():
    """主函数"""
    tester = ScreenshotOptimizerMSSTest()
    tester.run_test()

if __name__ == "__main__":
    main()