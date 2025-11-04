#!/usr/bin/env python3
"""
MSS截图与ONNX推理集成测试
验证MSS截图系统与ONNX模型的完整工作流程
"""

import numpy as np
import onnxruntime as ort
import cv2
import time
import mss
import torch
from pathlib import Path
import threading
import queue

# 导入增强检测配置
try:
    from enhanced_detection_config import EnhancedDetectionConfig
    enhanced_config = EnhancedDetectionConfig()
    print("✅ 增强检测配置加载成功")
except ImportError as e:
    print(f"❌ 无法导入增强检测配置: {e}")
    exit(1)

class MSSOnnnxIntegrationTest:
    def __init__(self):
        self.model_path = 'yolov5s320Half.onnx'
        self.session = None
        self.capture_region = None
        
        # 性能统计
        self.frame_count = 0
        self.total_capture_time = 0
        self.total_inference_time = 0
        self.start_time = None
        
    def setup_capture_region(self):
        """设置截图区域"""
        print("🔧 设置截图区域...")
        
        # 获取屏幕分辨率
        try:
            import win32api
            screen_width = win32api.GetSystemMetrics(0)
            screen_height = win32api.GetSystemMetrics(1)
        except ImportError:
            # 如果win32api不可用，使用默认分辨率
            screen_width = 1920
            screen_height = 1080
            print("[WARNING] 无法获取屏幕分辨率，使用默认值 1920x1080")
        
        # 使用增强检测配置计算截图区域
        left, top, right, bottom = enhanced_config.get_screen_center_region()
        
        self.capture_region = {
            "left": left,
            "top": top, 
            "width": right - left,
            "height": bottom - top
        }
        
        print(f"   屏幕分辨率: {screen_width}x{screen_height}")
        print(f"   截图区域: {self.capture_region}")
        print(f"   区域大小: {self.capture_region['width']}x{self.capture_region['height']}")
    
    def create_onnx_session(self):
        """创建ONNX会话"""
        try:
            so = ort.SessionOptions()
            so.log_severity_level = 3
            so.inter_op_num_threads = 1
            so.intra_op_num_threads = 1
            so.execution_mode = ort.ExecutionMode.ORT_SEQUENTIAL
            so.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
            
            providers = [
                ('DmlExecutionProvider', {
                    'device_id': 0,
                    'disable_metacommands': False,
                    'enable_dynamic_graph_fusion': True,
                }),
                ('CPUExecutionProvider', {
                    'arena_extend_strategy': 'kSameAsRequested',
                    'enable_cpu_mem_arena': True,
                    'memory_pattern_optimization': True,
                })
            ]
            
            self.session = ort.InferenceSession(self.model_path, sess_options=so, providers=providers)
            print(f"✅ ONNX会话创建成功")
            print(f"📋 使用的提供者: {self.session.get_providers()}")
            return True
            
        except Exception as e:
            print(f"❌ ONNX会话创建失败: {e}")
            return False
    
    def capture_frame_mss(self):
        """使用MSS捕获帧"""
        capture_start = time.time()
        
        with mss.mss() as sct:
            screenshot = sct.grab(self.capture_region)
            # 转换为numpy数组
            frame = np.array(screenshot)[:, :, :3]  # 移除alpha通道
            
        capture_time = time.time() - capture_start
        self.total_capture_time += capture_time
        
        return frame, capture_time
    
    def preprocess_frame(self, frame):
        """预处理帧（模拟main_onnx.py的逻辑）"""
        # 缩放到模型输入尺寸
        target_size = enhanced_config.MODEL_INPUT_SIZE  # 320
        if frame.shape[:2] != (target_size, target_size):
            frame = cv2.resize(frame, (target_size, target_size))
        
        # 转换为torch格式
        im = torch.from_numpy(frame)
        
        # 检查alpha通道
        if im.shape[2] == 4:
            im = im[:, :, :3]
        
        # 转换为CHW格式
        im = torch.movedim(im, 2, 0)  # HWC -> CHW
        
        # 转换为float16
        im = im.half()
        
        # 归一化
        im /= 255
        
        # 添加批次维度
        if len(im.shape) == 3:
            im = im[None]
        
        # 转换为numpy数组
        im = im.cpu().numpy()
        
        return im
    
    def run_inference(self, processed_frame):
        """运行ONNX推理"""
        inference_start = time.time()
        
        input_name = self.session.get_inputs()[0].name
        outputs = self.session.run(None, {input_name: processed_frame})
        
        inference_time = time.time() - inference_start
        self.total_inference_time += inference_time
        
        return outputs, inference_time
    
    def process_detections(self, outputs):
        """处理检测结果"""
        # 简单的检测处理（计算检测数量）
        detections = outputs[0]  # (1, 6300, 85)
        
        # 简单的置信度过滤
        confidence_threshold = 0.5
        confidences = detections[0, :, 4]  # 获取置信度
        valid_detections = np.sum(confidences > confidence_threshold)
        
        return valid_detections
    
    def single_frame_test(self):
        """单帧测试"""
        print("\n🖼️ 单帧测试:")
        print("=" * 50)
        
        try:
            # 1. 截图
            frame, capture_time = self.capture_frame_mss()
            print(f"📸 截图成功: {frame.shape}, 耗时: {capture_time*1000:.2f}ms")
            
            # 2. 预处理
            preprocess_start = time.time()
            processed_frame = self.preprocess_frame(frame)
            preprocess_time = time.time() - preprocess_start
            print(f"🔄 预处理完成: {processed_frame.shape}, 耗时: {preprocess_time*1000:.2f}ms")
            
            # 3. 推理
            outputs, inference_time = self.run_inference(processed_frame)
            print(f"🧠 推理完成: {outputs[0].shape}, 耗时: {inference_time*1000:.2f}ms")
            
            # 4. 处理检测结果
            detections = self.process_detections(outputs)
            print(f"🎯 检测到 {detections} 个目标")
            
            # 总时间
            total_time = capture_time + preprocess_time + inference_time
            fps = 1.0 / total_time
            print(f"⏱️ 总耗时: {total_time*1000:.2f}ms, FPS: {fps:.1f}")
            
            return True
            
        except Exception as e:
            print(f"❌ 单帧测试失败: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    def continuous_test(self, duration=10):
        """连续测试"""
        print(f"\n🔄 连续测试 ({duration}秒):")
        print("=" * 50)
        
        self.frame_count = 0
        self.total_capture_time = 0
        self.total_inference_time = 0
        self.start_time = time.time()
        
        end_time = self.start_time + duration
        
        try:
            while time.time() < end_time:
                # 完整的处理流程
                frame, capture_time = self.capture_frame_mss()
                processed_frame = self.preprocess_frame(frame)
                outputs, inference_time = self.run_inference(processed_frame)
                detections = self.process_detections(outputs)
                
                self.frame_count += 1
                
                # 每100帧显示一次进度
                if self.frame_count % 100 == 0:
                    elapsed = time.time() - self.start_time
                    current_fps = self.frame_count / elapsed
                    print(f"📊 处理了 {self.frame_count} 帧, 当前FPS: {current_fps:.1f}")
            
            # 计算最终统计
            total_elapsed = time.time() - self.start_time
            avg_fps = self.frame_count / total_elapsed
            avg_capture_time = self.total_capture_time / self.frame_count * 1000
            avg_inference_time = self.total_inference_time / self.frame_count * 1000
            
            print(f"\n📈 性能统计:")
            print(f"   总帧数: {self.frame_count}")
            print(f"   总时间: {total_elapsed:.2f}秒")
            print(f"   平均FPS: {avg_fps:.1f}")
            print(f"   平均截图时间: {avg_capture_time:.2f}ms")
            print(f"   平均推理时间: {avg_inference_time:.2f}ms")
            
            return True
            
        except Exception as e:
            print(f"❌ 连续测试失败: {e}")
            return False
    
    def run_integration_test(self):
        """运行集成测试"""
        print("🚀 MSS + ONNX 集成测试器")
        print("=" * 60)
        
        # 检查模型文件
        if not Path(self.model_path).exists():
            print(f"❌ 模型文件不存在: {self.model_path}")
            return False
        
        # 设置截图区域
        self.setup_capture_region()
        
        # 创建ONNX会话
        if not self.create_onnx_session():
            return False
        
        # 单帧测试
        if not self.single_frame_test():
            return False
        
        # 连续测试
        if not self.continuous_test(duration=5):  # 5秒测试
            return False
        
        print("\n✅ 集成测试完成！")
        print("💡 结论:")
        print("   - MSS截图系统工作正常")
        print("   - ONNX推理系统工作正常")
        print("   - 数据类型转换正确")
        print("   - 完整工作流程验证成功")
        
        return True

if __name__ == "__main__":
    tester = MSSOnnnxIntegrationTest()
    success = tester.run_integration_test()
    
    if success:
        print("\n🎉 MSS + ONNX 集成测试成功！")
        print("   系统已准备好进行实际使用")
    else:
        print("\n❌ 集成测试失败，需要进一步调查")