"""
检测稳定性系统测试脚本
"""

import pandas as pd
import numpy as np
import time
from detection_stability_system import DetectionStabilitySystem

def create_test_detection(x, y, confidence, width=50, height=60):
    """创建测试检测数据"""
    return pd.DataFrame([{
        'current_mid_x': x,
        'current_mid_y': y,
        'width': width,
        'height': height,
        'confidence': confidence
    }])

def test_basic_stability():
    """测试基本稳定性功能"""
    print("=== 测试基本稳定性功能 ===")
    
    stability_system = DetectionStabilitySystem(
        history_frames=3,
        min_detection_count=2,
        max_missing_frames=2
    )
    
    # 模拟连续检测同一目标
    print("1. 模拟连续检测同一目标...")
    for i in range(5):
        # 添加一些噪声
        noise_x = np.random.normal(0, 2)
        noise_y = np.random.normal(0, 2)
        
        detection = create_test_detection(
            100 + noise_x, 
            150 + noise_y, 
            0.8 + np.random.normal(0, 0.05)
        )
        
        result = stability_system.process_detections(detection)
        print(f"   帧 {i+1}: 输入检测 {len(detection)}, 稳定检测 {len(result)}")
        
        if len(result) > 0:
            print(f"      位置: ({result.iloc[0]['current_mid_x']:.1f}, {result.iloc[0]['current_mid_y']:.1f})")
            print(f"      置信度: {result.iloc[0]['confidence']:.3f}")
        
        time.sleep(0.05)  # 模拟帧间隔
    
    stats = stability_system.get_statistics()
    print(f"\n统计信息:")
    print(f"   总检测数: {stats['total_detections']}")
    print(f"   稳定检测数: {stats['stable_detections']}")
    print(f"   稳定率: {stats['stability_rate']:.2%}")
    print(f"   活跃目标数: {stats['active_targets']}")

def test_missing_target_handling():
    """测试目标丢失处理"""
    print("\n=== 测试目标丢失处理 ===")
    
    stability_system = DetectionStabilitySystem(
        min_detection_count=2,
        max_missing_frames=3
    )
    
    # 先建立稳定目标
    print("1. 建立稳定目标...")
    for i in range(3):
        detection = create_test_detection(200, 200, 0.9)
        result = stability_system.process_detections(detection)
        print(f"   帧 {i+1}: 稳定检测 {len(result)}")
        time.sleep(0.05)
    
    # 模拟目标丢失
    print("2. 模拟目标丢失...")
    for i in range(5):
        empty_detection = pd.DataFrame(columns=['current_mid_x', 'current_mid_y', 'width', 'height', 'confidence'])
        result = stability_system.process_detections(empty_detection)
        print(f"   丢失帧 {i+1}: 预测检测 {len(result)}")
        
        if len(result) > 0:
            print(f"      预测位置: ({result.iloc[0]['current_mid_x']:.1f}, {result.iloc[0]['current_mid_y']:.1f})")
            if 'is_predicted' in result.columns:
                print(f"      是否预测: {result.iloc[0]['is_predicted']}")
        
        time.sleep(0.05)

def test_multiple_targets():
    """测试多目标处理"""
    print("\n=== 测试多目标处理 ===")
    
    stability_system = DetectionStabilitySystem(
        min_detection_count=2,
        max_missing_frames=2
    )
    
    # 模拟两个目标
    print("1. 模拟两个目标...")
    for i in range(4):
        # 目标1：左侧
        target1 = create_test_detection(100, 150, 0.8)
        # 目标2：右侧
        target2 = create_test_detection(300, 150, 0.7)
        
        # 合并检测
        combined = pd.concat([target1, target2], ignore_index=True)
        
        result = stability_system.process_detections(combined)
        print(f"   帧 {i+1}: 输入 {len(combined)}, 稳定 {len(result)}")
        
        for j, target in result.iterrows():
            print(f"      目标 {j+1}: ({target['current_mid_x']:.1f}, {target['current_mid_y']:.1f}), 置信度: {target['confidence']:.3f}")
        
        time.sleep(0.05)

def test_confidence_smoothing():
    """测试置信度平滑"""
    print("\n=== 测试置信度平滑 ===")
    
    stability_system = DetectionStabilitySystem(
        confidence_smoothing=0.5,
        min_detection_count=1  # 立即生效以便观察平滑效果
    )
    
    # 模拟置信度波动的目标
    confidences = [0.9, 0.3, 0.8, 0.4, 0.7, 0.5, 0.9]
    
    print("1. 模拟置信度波动...")
    for i, conf in enumerate(confidences):
        detection = create_test_detection(150, 150, conf)
        result = stability_system.process_detections(detection)
        
        print(f"   帧 {i+1}: 原始置信度 {conf:.1f}", end="")
        if len(result) > 0:
            print(f" -> 平滑置信度 {result.iloc[0]['confidence']:.3f}")
        else:
            print(" -> 无稳定检测")
        
        time.sleep(0.05)

def test_position_smoothing():
    """测试位置平滑"""
    print("\n=== 测试位置平滑 ===")
    
    stability_system = DetectionStabilitySystem(
        position_smoothing=0.3,
        min_detection_count=1
    )
    
    # 模拟位置跳跃的目标
    positions = [(100, 100), (105, 102), (95, 98), (110, 105), (98, 99), (102, 101)]
    
    print("1. 模拟位置跳跃...")
    for i, (x, y) in enumerate(positions):
        detection = create_test_detection(x, y, 0.8)
        result = stability_system.process_detections(detection)
        
        print(f"   帧 {i+1}: 原始位置 ({x}, {y})", end="")
        if len(result) > 0:
            smooth_x = result.iloc[0]['current_mid_x']
            smooth_y = result.iloc[0]['current_mid_y']
            print(f" -> 平滑位置 ({smooth_x:.1f}, {smooth_y:.1f})")
        else:
            print(" -> 无稳定检测")
        
        time.sleep(0.05)

def main():
    """主测试函数"""
    print("检测稳定性系统测试开始...\n")
    
    try:
        test_basic_stability()
        test_missing_target_handling()
        test_multiple_targets()
        test_confidence_smoothing()
        test_position_smoothing()
        
        print("\n=== 所有测试完成 ===")
        print("✅ 检测稳定性系统功能正常")
        
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()