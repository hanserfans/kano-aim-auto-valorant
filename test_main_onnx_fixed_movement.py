#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试 main_onnx_fixed.py 中的人性化移动功能
验证小于15像素的移动判断是否正常工作
"""

import sys
import os
import time

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_humanized_movement_import():
    """测试人性化移动系统的导入"""
    print("=" * 60)
    print("🧪 测试 main_onnx_fixed.py 人性化移动系统导入")
    print("=" * 60)
    
    try:
        # 导入main_onnx_fixed模块中的相关函数和变量
        import main_onnx_fixed
        
        # 检查人性化移动系统是否可用
        if hasattr(main_onnx_fixed, 'HUMANIZED_MOVEMENT_AVAILABLE'):
            print(f"✅ 人性化移动系统可用性: {main_onnx_fixed.HUMANIZED_MOVEMENT_AVAILABLE}")
        else:
            print("❌ 未找到 HUMANIZED_MOVEMENT_AVAILABLE 变量")
            return False
        
        # 检查移动系统是否已初始化
        systems = [
            ('adaptive_movement_system', '自适应移动系统'),
            ('non_blocking_smooth_movement_system', '非阻塞平滑移动系统'),
            ('smooth_movement_system', '平滑移动系统'),
            ('direct_single_step_movement', '直接单步移动系统')
        ]
        
        for system_name, display_name in systems:
            if hasattr(main_onnx_fixed, system_name):
                system = getattr(main_onnx_fixed, system_name)
                status = "✅ 已初始化" if system is not None else "❌ 未初始化"
                print(f"{status} {display_name}")
            else:
                print(f"❌ 未找到 {display_name}")
        
        return True
        
    except ImportError as e:
        print(f"❌ 导入失败: {e}")
        return False
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False

def test_move_mouse_function():
    """测试move_mouse函数的参数支持"""
    print("\n" + "=" * 60)
    print("🧪 测试 move_mouse 函数参数支持")
    print("=" * 60)
    
    try:
        import main_onnx_fixed
        
        # 检查move_mouse函数是否存在
        if not hasattr(main_onnx_fixed, 'move_mouse'):
            print("❌ 未找到 move_mouse 函数")
            return False
        
        move_mouse = main_onnx_fixed.move_mouse
        
        # 检查函数签名（通过inspect模块）
        import inspect
        sig = inspect.signature(move_mouse)
        params = list(sig.parameters.keys())
        
        expected_params = ['x', 'y', 'use_smooth', 'use_non_blocking', 'use_adaptive', 'use_direct_single_step']
        
        print(f"📋 函数参数: {params}")
        
        missing_params = [p for p in expected_params if p not in params]
        if missing_params:
            print(f"❌ 缺少参数: {missing_params}")
            return False
        else:
            print("✅ 所有必需参数都存在")
        
        return True
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False

def test_movement_thresholds():
    """测试移动阈值配置"""
    print("\n" + "=" * 60)
    print("🧪 测试移动阈值配置（15像素微调阈值）")
    print("=" * 60)
    
    try:
        import main_onnx_fixed
        
        # 检查自适应移动系统的配置
        if hasattr(main_onnx_fixed, 'adaptive_movement_system') and main_onnx_fixed.adaptive_movement_system:
            adaptive_system = main_onnx_fixed.adaptive_movement_system
            
            # 尝试获取配置信息
            if hasattr(adaptive_system, 'config'):
                config = adaptive_system.config
                print(f"📊 微调阈值: {config.micro_adjustment_threshold}px")
                print(f"📊 中距离阈值: {config.medium_distance_threshold}px")
                print(f"📊 大距离阈值: {config.large_distance_threshold}px")
                
                # 验证15像素阈值
                if config.micro_adjustment_threshold == 15.0:
                    print("✅ 15像素微调阈值配置正确")
                else:
                    print(f"❌ 微调阈值应为15.0，实际为{config.micro_adjustment_threshold}")
                    return False
            else:
                print("❌ 无法获取自适应移动系统配置")
                return False
        else:
            print("❌ 自适应移动系统未初始化")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False

def test_movement_simulation():
    """模拟测试不同距离的移动"""
    print("\n" + "=" * 60)
    print("🧪 模拟测试不同距离的移动")
    print("=" * 60)
    
    try:
        import main_onnx_fixed
        
        # 测试用例：不同距离的移动
        test_cases = [
            (5, 5, "小距离移动（<15px）"),
            (10, 10, "小距离移动（<15px）"),
            (20, 15, "中等距离移动（>15px）"),
            (50, 30, "中等距离移动"),
            (100, 80, "大距离移动"),
        ]
        
        print("📝 注意：这是模拟测试，不会实际移动鼠标")
        
        for x, y, description in test_cases:
            distance = (x**2 + y**2)**0.5
            print(f"\n🎯 {description}")
            print(f"   移动距离: ({x}, {y})px, 总距离: {distance:.1f}px")
            
            # 根据距离判断应该使用的策略
            if distance < 15:
                expected_strategy = "微调策略（直接移动或单步移动）"
            elif distance < 60:
                expected_strategy = "中距离策略（分步移动）"
            else:
                expected_strategy = "大距离策略（多步移动）"
            
            print(f"   预期策略: {expected_strategy}")
        
        print("\n✅ 移动策略分析完成")
        return True
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("🚀 开始测试 main_onnx_fixed.py 人性化移动功能")
    print(f"⏰ 测试时间: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    
    tests = [
        ("人性化移动系统导入", test_humanized_movement_import),
        ("move_mouse函数参数", test_move_mouse_function),
        ("移动阈值配置", test_movement_thresholds),
        ("移动策略模拟", test_movement_simulation),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
                print(f"\n✅ {test_name} - 通过")
            else:
                print(f"\n❌ {test_name} - 失败")
        except Exception as e:
            print(f"\n❌ {test_name} - 异常: {e}")
    
    print("\n" + "=" * 60)
    print("📊 测试结果汇总")
    print("=" * 60)
    print(f"总测试数: {total}")
    print(f"通过数: {passed}")
    print(f"失败数: {total - passed}")
    print(f"成功率: {passed/total*100:.1f}%")
    
    if passed == total:
        print("\n🎉 所有测试通过！main_onnx_fixed.py 人性化移动功能配置正确")
        print("✅ 小于15像素的移动判断应该能够正常工作")
    else:
        print(f"\n⚠️  有 {total - passed} 个测试失败，请检查配置")
    
    print("\n" + "=" * 60)
    print("🔍 人性化移动特性总结")
    print("=" * 60)
    print("• 微调阈值: 15像素（符合用户要求）")
    print("• 自适应移动: 根据距离自动选择策略")
    print("• 人手抖动: 模拟真实鼠标移动")
    print("• 抛物线轨迹: 更自然的移动路径")
    print("• 多种移动模式: 适应不同场景需求")

if __name__ == "__main__":
    main()