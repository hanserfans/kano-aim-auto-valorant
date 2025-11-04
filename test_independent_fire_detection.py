#!/usr/bin/env python3
"""
独立开火检测系统测试脚本
测试独立开火检测系统的功能和性能
"""

import time
import numpy as np
import pandas as pd
from independent_fire_detection_system import IndependentFireDetectionSystem, FrameData, FireDetectionConfig
from fire_detection_integration import FireDetectionIntegration

def create_test_frame_data(has_target=True):
    """创建测试用的帧数据"""
    # 创建640x640的测试图像
    test_image = np.random.randint(0, 255, (640, 640, 3), dtype=np.uint8)
    
    if has_target:
        # 创建一个接近准星的目标
        targets_data = {
            'x1': [310],
            'y1': [310], 
            'x2': [330],
            'y2': [330],
            'confidence': [0.85],
            'class': [0],
            'head_x': [320],  # 准星位置
            'head_y': [320]   # 准星位置
        }
        targets = pd.DataFrame(targets_data)
    else:
        # 空目标
        targets = pd.DataFrame(columns=['x1', 'y1', 'x2', 'y2', 'confidence', 'class', 'head_x', 'head_y'])
    
    return FrameData(
        image=test_image,
        targets=targets,
        timestamp=time.time()
    )

def test_independent_fire_detection():
    """测试独立开火检测系统"""
    print("🎯 开始测试独立开火检测系统...")
    
    # 创建配置
    config = FireDetectionConfig(
        crosshair_x=320,
        crosshair_y=320,
        fire_threshold=15.0,
        min_confidence=0.7,
        cooldown_time=0.1
    )
    
    # 创建独立开火检测系统
    fire_system = IndependentFireDetectionSystem(config)
    
    # 测试计数器
    fire_count = 0
    
    def test_fire_callback():
        nonlocal fire_count
        fire_count += 1
        print(f"🔥 开火回调被触发！总开火次数: {fire_count}")
    
    # 设置开火回调
    fire_system.set_fire_callback(test_fire_callback)
    
    # 启动系统
    fire_system.start()
    print("✅ 独立开火检测系统已启动")
    
    try:
        # 测试1: 无目标情况
        print("\n📋 测试1: 无目标情况")
        for i in range(5):
            frame_data = create_test_frame_data(has_target=False)
            fire_system.update_frame_data(frame_data)
            time.sleep(0.05)
        
        # 测试2: 有目标但距离较远
        print("\n📋 测试2: 有目标但距离较远")
        for i in range(5):
            frame_data = create_test_frame_data(has_target=True)
            # 修改目标位置，使其远离准星
            frame_data.targets.loc[0, 'head_x'] = 280
            frame_data.targets.loc[0, 'head_y'] = 280
            fire_system.update_frame_data(frame_data)
            time.sleep(0.05)
        
        # 测试3: 目标接近准星
        print("\n📋 测试3: 目标接近准星（应该开火）")
        for i in range(5):
            frame_data = create_test_frame_data(has_target=True)
            # 目标头部位置接近准星
            frame_data.targets.loc[0, 'head_x'] = 322
            frame_data.targets.loc[0, 'head_y'] = 318
            fire_system.update_frame_data(frame_data)
            time.sleep(0.15)  # 等待冷却时间
        
        # 等待一段时间让系统处理
        time.sleep(1.0)
        
        # 获取统计信息
        stats = fire_system.get_statistics()
        print(f"\n📊 系统统计信息:")
        print(f"   检测次数: {stats['detection_count']}")
        print(f"   开火次数: {stats['fire_count']}")
        print(f"   平均检测时间: {stats['avg_detection_time']:.4f}秒")
        print(f"   系统状态: {stats['status']}")
        
    finally:
        # 停止系统
        fire_system.stop()
        print("🛑 独立开火检测系统已停止")

def test_fire_detection_integration():
    """测试开火检测集成系统"""
    print("\n🔧 开始测试开火检测集成系统...")
    
    # 模拟主程序的开火函数
    def mock_auto_fire():
        print("🎯 模拟 auto_fire() 被调用")
        return True
    
    def mock_auto_fire_fast():
        print("⚡ 模拟 auto_fire_fast() 被调用")
        return True
    
    # 创建集成系统
    integration = FireDetectionIntegration(
        auto_fire_func=mock_auto_fire,
        auto_fire_fast_func=mock_auto_fire_fast
    )
    
    # 启动集成系统
    integration.start()
    print("✅ 开火检测集成系统已启动")
    
    try:
        # 测试更新帧数据
        print("\n📋 测试集成系统帧数据更新...")
        for i in range(3):
            frame_data = create_test_frame_data(has_target=True)
            # 目标接近准星
            frame_data.targets.loc[0, 'head_x'] = 318
            frame_data.targets.loc[0, 'head_y'] = 322
            
            integration.update_frame_data(frame_data.targets, frame_data.image)
            time.sleep(0.2)
        
        # 获取统计信息
        stats = integration.get_statistics()
        print(f"\n📊 集成系统统计信息:")
        print(f"   检测次数: {stats['detection_count']}")
        print(f"   开火次数: {stats['fire_count']}")
        print(f"   平均检测时间: {stats['avg_detection_time']:.4f}秒")
        
    finally:
        # 停止集成系统
        integration.stop()
        print("🛑 开火检测集成系统已停止")

def main():
    """主测试函数"""
    print("=" * 60)
    print("🎯 独立开火检测系统测试")
    print("=" * 60)
    
    try:
        # 测试独立系统
        test_independent_fire_detection()
        
        # 测试集成系统
        test_fire_detection_integration()
        
        print("\n✅ 所有测试完成！")
        
    except Exception as e:
        print(f"\n❌ 测试过程中发生错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()