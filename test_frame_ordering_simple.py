#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
帧时间顺序管理简化测试
快速验证核心功能
"""

import numpy as np
import time
from frame_ordering_fix import FrameOrderingManager

def test_frame_ordering():
    """测试帧时间顺序功能"""
    print("🧪 测试帧时间顺序管理")
    print("=" * 50)
    
    # 创建帧管理器
    manager = FrameOrderingManager(max_frame_age=0.1, buffer_size=5)
    
    # 模拟乱序到达的帧
    current_time = time.time()
    test_frames = [
        {'id': 1, 'timestamp': current_time + 0.01, 'source': 'thread_A'},
        {'id': 2, 'timestamp': current_time + 0.03, 'source': 'thread_B'},  # 最新
        {'id': 3, 'timestamp': current_time + 0.005, 'source': 'thread_C'}, # 最旧
        {'id': 4, 'timestamp': current_time + 0.02, 'source': 'thread_A'},
    ]
    
    print("📥 添加乱序帧:")
    for frame_info in test_frames:
        frame_data = {
            'frame': np.zeros((100, 100, 3)),
            'timestamp': frame_info['timestamp'],
            'frame_id': frame_info['id'],
            'source': frame_info['source']
        }
        
        success = manager.add_frame(frame_data)
        age_ms = (time.time() - frame_info['timestamp']) * 1000
        print(f"  帧 {frame_info['id']} ({frame_info['source']}) - 年龄: {age_ms:.1f}ms - {'✅' if success else '❌'}")
    
    print(f"\n📊 管理器状态:")
    stats = manager.get_stats()
    print(f"  缓冲区大小: {stats['buffer_status']['buffer_size']}")
    print(f"  统计信息: {stats}")
    
    print(f"\n📤 按时间顺序获取帧:")
    retrieved_frames = []
    while True:
        frame = manager.get_latest_frame()
        if frame is None:
            break
        retrieved_frames.append(frame)
        age_ms = frame.get('frame_age', 0) * 1000
        print(f"  帧 {frame['frame_id']} ({frame['source']}) - 年龄: {age_ms:.1f}ms")
    
    # 验证时间顺序
    if len(retrieved_frames) > 1:
        is_ordered = all(
            retrieved_frames[i]['timestamp'] >= retrieved_frames[i+1]['timestamp']
            for i in range(len(retrieved_frames)-1)
        )
        print(f"\n✅ 时间顺序正确: {'是' if is_ordered else '否'}")
    else:
        print(f"\n⚠️ 获取到的帧数量不足以验证顺序")
    
    return True

def test_frame_age_filtering():
    """测试帧年龄过滤"""
    print("\n🧪 测试帧年龄过滤")
    print("=" * 50)
    
    manager = FrameOrderingManager(max_frame_age=0.05, buffer_size=10)  # 50ms最大年龄
    
    current_time = time.time()
    test_cases = [
        {'age_offset': -0.02, 'should_accept': True, 'desc': '新帧 (20ms前)'},
        {'age_offset': -0.08, 'should_accept': False, 'desc': '旧帧 (80ms前)'},
        {'age_offset': -0.01, 'should_accept': True, 'desc': '很新帧 (10ms前)'},
        {'age_offset': -0.1, 'should_accept': False, 'desc': '很旧帧 (100ms前)'},
    ]
    
    print("📥 测试不同年龄的帧:")
    for i, case in enumerate(test_cases):
        frame_data = {
            'frame': np.zeros((100, 100, 3)),
            'timestamp': current_time + case['age_offset'],
            'frame_id': i + 1
        }
        
        success = manager.add_frame(frame_data)
        age_ms = abs(case['age_offset']) * 1000
        expected = "接受" if case['should_accept'] else "拒绝"
        actual = "接受" if success else "拒绝"
        status = "✅" if (success == case['should_accept']) else "❌"
        
        print(f"  {case['desc']} (年龄: {age_ms:.0f}ms) - 预期: {expected}, 实际: {actual} {status}")
    
    return True

def test_performance():
    """测试性能"""
    print("\n🧪 测试性能")
    print("=" * 50)
    
    manager = FrameOrderingManager(max_frame_age=0.1, buffer_size=20)
    
    # 测试大量帧的处理
    num_frames = 1000
    start_time = time.time()
    
    for i in range(num_frames):
        frame_data = {
            'frame': np.random.randint(0, 255, (320, 320, 3), dtype=np.uint8),
            'timestamp': time.time(),
            'frame_id': i
        }
        manager.add_frame(frame_data)
        
        # 每10帧获取一次最新帧
        if i % 10 == 0:
            manager.get_latest_frame()
    
    processing_time = time.time() - start_time
    fps = num_frames / processing_time
    
    print(f"📊 性能测试结果:")
    print(f"  处理帧数: {num_frames}")
    print(f"  总耗时: {processing_time*1000:.1f}ms")
    print(f"  平均每帧: {(processing_time/num_frames)*1000:.2f}ms")
    print(f"  理论FPS: {fps:.1f}")
    
    # 获取最终统计
    stats = manager.get_stats()
    print(f"  统计信息: {stats}")
    
    return True

def main():
    """主函数"""
    print("🚀 帧时间顺序管理简化测试")
    print("=" * 60)
    
    tests = [
        test_frame_ordering,
        test_frame_age_filtering,
        test_performance
    ]
    
    for test_func in tests:
        try:
            test_func()
        except Exception as e:
            print(f"❌ 测试失败: {e}")
            import traceback
            traceback.print_exc()
    
    print(f"\n🎉 测试完成！")
    print("=" * 60)

if __name__ == "__main__":
    main()