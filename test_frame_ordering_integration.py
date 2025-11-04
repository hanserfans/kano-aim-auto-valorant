#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
帧时间顺序管理集成测试
模拟实际多线程截图场景，验证帧时间顺序管理的效果
"""

import numpy as np
import time
import threading
import queue
from typing import Dict, List
import matplotlib.pyplot as plt
from frame_ordering_fix import FrameOrderingManager

class MockScreenshotSystem:
    """模拟截图系统"""
    
    def __init__(self, fps: int = 60):
        self.fps = fps
        self.frame_interval = 1.0 / fps
        self.running = False
        self.frame_counter = 0
        self.screenshot_threads = []
        self.frame_queue = queue.Queue()
        
    def start(self, num_threads: int = 3):
        """启动多线程截图"""
        self.running = True
        
        for i in range(num_threads):
            thread = threading.Thread(
                target=self._screenshot_worker,
                args=(i,),
                daemon=True,
                name=f"ScreenshotThread-{i}"
            )
            thread.start()
            self.screenshot_threads.append(thread)
        
        print(f"[INFO] 🖼️ 模拟截图系统启动 - {num_threads}个线程，目标FPS: {self.fps}")
    
    def stop(self):
        """停止截图"""
        self.running = False
        for thread in self.screenshot_threads:
            thread.join(timeout=1.0)
        self.screenshot_threads.clear()
    
    def _screenshot_worker(self, worker_id: int):
        """截图工作线程"""
        last_capture_time = time.time()
        
        while self.running:
            try:
                current_time = time.time()
                
                # 模拟不同线程的截图延迟
                thread_delay = worker_id * 0.001  # 每个线程延迟1ms
                time.sleep(thread_delay)
                
                # 检查是否到了截图时间
                if current_time - last_capture_time >= self.frame_interval:
                    # 创建模拟帧
                    frame_data = {
                        'frame': np.random.randint(0, 255, (320, 320, 3), dtype=np.uint8),
                        'timestamp': time.time(),
                        'worker_id': worker_id,
                        'frame_counter': self.frame_counter
                    }
                    
                    self.frame_counter += 1
                    
                    # 模拟队列满的情况
                    try:
                        self.frame_queue.put_nowait(frame_data)
                    except queue.Full:
                        # 丢弃旧帧
                        try:
                            self.frame_queue.get_nowait()
                            self.frame_queue.put_nowait(frame_data)
                        except queue.Empty:
                            pass
                    
                    last_capture_time = current_time
                
                # 模拟截图间隔
                time.sleep(self.frame_interval / 4)
                
            except Exception as e:
                print(f"[ERROR] 截图线程 {worker_id} 错误: {e}")
                time.sleep(0.01)
    
    def get_frame(self) -> Dict:
        """获取帧"""
        try:
            return self.frame_queue.get_nowait()
        except queue.Empty:
            return None


class FrameOrderingTestSuite:
    """帧时间顺序测试套件"""
    
    def __init__(self):
        self.test_results = {}
    
    def test_basic_ordering(self):
        """测试基本时间顺序"""
        print("\n🧪 测试1: 基本时间顺序")
        print("-" * 50)
        
        manager = FrameOrderingManager(max_frame_age=0.1, buffer_size=5)
        
        # 添加时间顺序混乱的帧
        timestamps = [time.time() + offset for offset in [0.02, 0.01, 0.03, 0.005]]
        frame_sources = ['thread_1', 'thread_2', 'thread_3', 'thread_4']
        
        for i, (ts, source) in enumerate(zip(timestamps, frame_sources)):
            frame_data = {
                'frame': np.zeros((100, 100, 3)),
                'timestamp': ts,
                'source': source,
                'original_order': i
            }
            manager.add_frame(frame_data)
        
        # 获取帧并检查顺序
        retrieved_frames = []
        while True:
            frame = manager.get_latest_frame()
            if frame is None:
                break
            retrieved_frames.append(frame)
        
        # 验证时间顺序
        is_ordered = all(
            retrieved_frames[i]['timestamp'] >= retrieved_frames[i+1]['timestamp']
            for i in range(len(retrieved_frames)-1)
        )
        
        print(f"添加顺序: {[f['source'] for f in [{'source': s} for s in frame_sources]]}")
        print(f"获取顺序: {[f['source'] for f in retrieved_frames]}")
        print(f"时间顺序正确: {'✅' if is_ordered else '❌'}")
        
        self.test_results['basic_ordering'] = is_ordered
        return is_ordered
    
    def test_frame_age_filtering(self):
        """测试帧年龄过滤"""
        print("\n🧪 测试2: 帧年龄过滤")
        print("-" * 50)
        
        manager = FrameOrderingManager(max_frame_age=0.05, buffer_size=10)
        
        current_time = time.time()
        test_frames = [
            {'timestamp': current_time - 0.1, 'source': 'old_frame', 'should_reject': True},
            {'timestamp': current_time - 0.02, 'source': 'valid_frame_1', 'should_reject': False},
            {'timestamp': current_time - 0.01, 'source': 'valid_frame_2', 'should_reject': False},
            {'timestamp': current_time - 0.08, 'source': 'very_old_frame', 'should_reject': True},
        ]
        
        accepted_count = 0
        rejected_count = 0
        
        for frame_info in test_frames:
            frame_data = {
                'frame': np.zeros((100, 100, 3)),
                'timestamp': frame_info['timestamp'],
                'source': frame_info['source']
            }
            
            success = manager.add_frame(frame_data)
            if success:
                accepted_count += 1
                print(f"✅ 接受: {frame_info['source']}")
            else:
                rejected_count += 1
                print(f"❌ 拒绝: {frame_info['source']} (年龄: {(current_time - frame_info['timestamp'])*1000:.1f}ms)")
        
        expected_accepted = sum(1 for f in test_frames if not f['should_reject'])
        expected_rejected = sum(1 for f in test_frames if f['should_reject'])
        
        age_filtering_correct = (accepted_count == expected_accepted and rejected_count == expected_rejected)
        print(f"\n年龄过滤正确: {'✅' if age_filtering_correct else '❌'}")
        print(f"预期接受/拒绝: {expected_accepted}/{expected_rejected}")
        print(f"实际接受/拒绝: {accepted_count}/{rejected_count}")
        
        self.test_results['frame_age_filtering'] = age_filtering_correct
        return age_filtering_correct
    
    def test_multithreaded_scenario(self):
        """测试多线程场景"""
        print("\n🧪 测试3: 多线程截图场景")
        print("-" * 50)
        
        # 创建模拟截图系统
        screenshot_system = MockScreenshotSystem(fps=30)
        frame_manager = FrameOrderingManager(max_frame_age=0.1, buffer_size=10)
        
        # 启动截图系统
        screenshot_system.start(num_threads=3)
        
        # 收集数据
        test_duration = 2.0  # 测试2秒
        start_time = time.time()
        
        frame_timestamps = []
        processing_delays = []
        frame_ages = []
        
        while time.time() - start_time < test_duration:
            # 从截图系统获取帧
            raw_frame = screenshot_system.get_frame()
            if raw_frame is not None:
                # 添加到帧管理器
                if frame_manager.add_frame(raw_frame):
                    # 立即尝试获取处理
                    processed_frame = frame_manager.get_latest_frame()
                    if processed_frame is not None:
                        current_time = time.time()
                        frame_age = processed_frame.get('frame_age', 0)
                        processing_delay = current_time - raw_frame['timestamp']
                        
                        frame_timestamps.append(processed_frame['timestamp'])
                        processing_delays.append(processing_delay)
                        frame_ages.append(frame_age)
            
            time.sleep(0.01)  # 10ms处理间隔
        
        # 停止截图系统
        screenshot_system.stop()
        
        # 分析结果
        if frame_timestamps:
            avg_processing_delay = np.mean(processing_delays) * 1000
            avg_frame_age = np.mean(frame_ages) * 1000
            max_frame_age = max(frame_ages) * 1000
            
            print(f"处理帧数: {len(frame_timestamps)}")
            print(f"平均处理延迟: {avg_processing_delay:.1f}ms")
            print(f"平均帧年龄: {avg_frame_age:.1f}ms")
            print(f"最大帧年龄: {max_frame_age:.1f}ms")
            
            # 检查是否有效控制了帧年龄
            frame_age_controlled = max_frame_age <= 100  # 最大帧年龄不超过100ms
            
            print(f"帧年龄控制: {'✅' if frame_age_controlled else '❌'}")
            
            self.test_results['multithreaded_scenario'] = {
                'success': frame_age_controlled,
                'avg_processing_delay': avg_processing_delay,
                'avg_frame_age': avg_frame_age,
                'max_frame_age': max_frame_age,
                'processed_frames': len(frame_timestamps)
            }
            
            return frame_age_controlled
        else:
            print("❌ 没有处理任何帧")
            self.test_results['multithreaded_scenario'] = {'success': False}
            return False
    
    def test_performance_impact(self):
        """测试性能影响"""
        print("\n🧪 测试4: 性能影响对比")
        print("-" * 50)
        
        # 测试无序列管理的性能
        print("测试无序列管理的处理性能...")
        start_time = time.time()
        simple_queue = queue.Queue()
        
        for i in range(1000):
            frame_data = {
                'frame': np.random.randint(0, 255, (320, 320, 3), dtype=np.uint8),
                'timestamp': time.time(),
                'frame_id': i
            }
            simple_queue.put(frame_data)
        
        processed_count = 0
        while not simple_queue.empty():
            frame = simple_queue.get()
            processed_count += 1
        
        simple_time = time.time() - start_time
        
        # 测试有序列管理的性能
        print("测试有序列管理的处理性能...")
        start_time = time.time()
        frame_manager = FrameOrderingManager(max_frame_age=0.1, buffer_size=50)
        
        for i in range(1000):
            frame_data = {
                'frame': np.random.randint(0, 255, (320, 320, 3), dtype=np.uint8),
                'timestamp': time.time(),
                'frame_id': i
            }
            frame_manager.add_frame(frame_data)
        
        processed_count = 0
        while True:
            frame = frame_manager.get_latest_frame()
            if frame is None:
                break
            processed_count += 1
        
        managed_time = time.time() - start_time
        
        # 计算性能影响
        performance_overhead = ((managed_time - simple_time) / simple_time) * 100
        
        print(f"简单队列处理时间: {simple_time*1000:.1f}ms")
        print(f"有序管理处理时间: {managed_time*1000:.1f}ms")
        print(f"性能开销: {performance_overhead:.1f}%")
        
        # 性能开销应该在合理范围内（<50%）
        performance_acceptable = performance_overhead < 50
        
        print(f"性能开销可接受: {'✅' if performance_acceptable else '❌'}")
        
        self.test_results['performance_impact'] = {
            'success': performance_acceptable,
            'simple_time': simple_time,
            'managed_time': managed_time,
            'overhead_percent': performance_overhead
        }
        
        return performance_acceptable
    
    def run_all_tests(self):
        """运行所有测试"""
        print("🚀 帧时间顺序管理集成测试")
        print("=" * 60)
        
        tests = [
            ('基本时间顺序', self.test_basic_ordering),
            ('帧年龄过滤', self.test_frame_age_filtering),
            ('多线程场景', self.test_multithreaded_scenario),
            ('性能影响', self.test_performance_impact)
        ]
        
        passed_tests = 0
        total_tests = len(tests)
        
        for test_name, test_func in tests:
            try:
                result = test_func()
                if result:
                    passed_tests += 1
            except Exception as e:
                print(f"❌ 测试 '{test_name}' 失败: {e}")
        
        # 总结
        print(f"\n📊 测试总结")
        print("=" * 60)
        print(f"通过测试: {passed_tests}/{total_tests}")
        print(f"成功率: {(passed_tests/total_tests)*100:.1f}%")
        
        if passed_tests == total_tests:
            print("🎉 所有测试通过！帧时间顺序管理系统工作正常")
        else:
            print("⚠️ 部分测试失败，需要进一步优化")
        
        return self.test_results


def main():
    """主函数"""
    test_suite = FrameOrderingTestSuite()
    results = test_suite.run_all_tests()
    
    # 保存测试结果
    print(f"\n💾 测试结果已保存到内存")
    for test_name, result in results.items():
        print(f"   • {test_name}: {result}")


if __name__ == "__main__":
    main()