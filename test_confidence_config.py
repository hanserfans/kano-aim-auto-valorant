#!/usr/bin/env python3
"""
测试置信度配置加载
验证config.py中的置信度设置是否正确
"""

import sys
import os

# 添加项目根目录到路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_confidence_config():
    """测试置信度配置"""
    print("🔍 测试置信度配置加载...")
    
    try:
        # 导入配置
        from config import confidence, yolov8Settings
        
        print(f"✅ 主要置信度配置: {confidence}")
        print(f"✅ YOLOv8置信度配置: {yolov8Settings['confidence']}")
        
        # 验证置信度值
        expected_confidence = 0.6
        
        if confidence == expected_confidence:
            print(f"✅ 主要置信度配置正确: {confidence}")
        else:
            print(f"❌ 主要置信度配置错误: 期望 {expected_confidence}, 实际 {confidence}")
            
        if yolov8Settings['confidence'] == expected_confidence:
            print(f"✅ YOLOv8置信度配置正确: {yolov8Settings['confidence']}")
        else:
            print(f"❌ YOLOv8置信度配置错误: 期望 {expected_confidence}, 实际 {yolov8Settings['confidence']}")
            
        # 显示完整的YOLOv8设置
        print("\n📋 完整的YOLOv8设置:")
        for key, value in yolov8Settings.items():
            print(f"  {key}: {value}")
            
        print("\n🎯 置信度配置测试完成！")
        print("💡 提示: 更高的置信度(0.6)将减少多线程截图处理中的误报检测")
        
        return True
        
    except Exception as e:
        print(f"❌ 配置加载失败: {e}")
        return False

if __name__ == "__main__":
    test_confidence_config()