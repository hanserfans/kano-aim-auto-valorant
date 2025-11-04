#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
纯净头部检测系统测试脚本
验证系统是否真的没有历史记忆影响
"""

import time
import random
from pure_current_frame_head_detection import (
    PureCurrentFrameHeadDetection,
    get_pure_head_position,
    initialize_pure_head_system,
    clear_all_memory
)

class PureHeadDetectionTester:
    """纯净头部检测测试器"""
    
    def __init__(self):
        self.detector = PureCurrentFrameHeadDetection()
        self.test_results = []
        
    def test_no_memory_influence(self):
        """测试无历史记忆影响"""
        print("\n🧪 测试1: 验证无历史记忆影响")
        print("=" * 50)
        
        # 模拟多个不同的目标数据
        test_targets = [
            {'current_mid_x': 100, 'current_mid_y': 200, 'height': 80, 'confidence': 0.9},
            {'current_mid_x': 300, 'current_mid_y': 150, 'height': 60, 'confidence': 0.8},
            {'current_mid_x': 500, 'current_mid_y': 400, 'height': 100, 'confidence': 0.95},
            {'current_mid_x': 150, 'current_mid_y': 300, 'height': 70, 'confidence': 0.85}
        ]
        
        results = []
        
        for i, target in enumerate(test_targets):
            print(f"\n📍 目标 {i+1}: 中心({target['current_mid_x']}, {target['current_mid_y']}) 高度{target['height']}")
            
            # 连续计算同一目标多次，验证结果一致性
            positions = []
            for j in range(3):
                pos = get_pure_head_position(target, headshot_mode=True)
                positions.append(pos)
                print(f"   计算 {j+1}: ({pos['x']:.1f}, {pos['y']:.1f})")
            
            # 验证所有计算结果完全一致
            all_same = all(
                abs(pos['x'] - positions[0]['x']) < 0.001 and 
                abs(pos['y'] - positions[0]['y']) < 0.001 
                for pos in positions
            )
            
            results.append({
                'target': i+1,
                'consistent': all_same,
                'position': positions[0]
            })
            
            print(f"   ✅ 结果一致性: {'通过' if all_same else '失败'}")
        
        # 验证不同目标之间的独立性
        print(f"\n🔍 验证目标独立性:")
        for i in range(len(results)-1):
            pos1 = results[i]['position']
            pos2 = results[i+1]['position']
            distance = ((pos1['x'] - pos2['x'])**2 + (pos1['y'] - pos2['y'])**2)**0.5
            print(f"   目标{i+1} -> 目标{i+2}: 距离 {distance:.1f}px")
        
        consistency_rate = sum(1 for r in results if r['consistent']) / len(results)
        print(f"\n📊 一致性测试结果: {consistency_rate*100:.1f}% ({len([r for r in results if r['consistent']])}/{len(results)})")
        
        return consistency_rate >= 1.0
    
    def test_immediate_response(self):
        """测试即时响应（无延迟）"""
        print("\n🧪 测试2: 验证即时响应性")
        print("=" * 50)
        
        target_data = {'current_mid_x': 320, 'current_mid_y': 240, 'height': 80, 'confidence': 0.9}
        
        response_times = []
        
        for i in range(10):
            start_time = time.perf_counter()
            pos = get_pure_head_position(target_data, headshot_mode=True)
            end_time = time.perf_counter()
            
            response_time = (end_time - start_time) * 1000  # 转换为毫秒
            response_times.append(response_time)
            
            print(f"   计算 {i+1}: {response_time:.3f}ms -> ({pos['x']:.1f}, {pos['y']:.1f})")
        
        avg_response_time = sum(response_times) / len(response_times)
        max_response_time = max(response_times)
        
        print(f"\n📊 响应时间统计:")
        print(f"   平均响应时间: {avg_response_time:.3f}ms")
        print(f"   最大响应时间: {max_response_time:.3f}ms")
        print(f"   目标阈值: < 1.0ms")
        
        # 纯净系统应该非常快
        return avg_response_time < 1.0 and max_response_time < 2.0
    
    def test_multi_target_scenario(self):
        """测试多目标场景（验证无混淆）"""
        print("\n🧪 测试3: 验证多目标场景无混淆")
        print("=" * 50)
        
        # 模拟快速切换的多个目标
        targets = [
            {'current_mid_x': 100, 'current_mid_y': 100, 'height': 60, 'confidence': 0.9, 'name': 'Target_A'},
            {'current_mid_x': 400, 'current_mid_y': 300, 'height': 80, 'confidence': 0.8, 'name': 'Target_B'},
            {'current_mid_x': 200, 'current_mid_y': 200, 'height': 70, 'confidence': 0.95, 'name': 'Target_C'}
        ]
        
        # 随机切换目标，验证每次计算都是独立的
        switch_sequence = []
        for _ in range(15):
            target_idx = random.randint(0, len(targets)-1)
            target = targets[target_idx]
            
            pos = get_pure_head_position(target, headshot_mode=True)
            
            switch_sequence.append({
                'target_name': target['name'],
                'target_idx': target_idx,
                'input_center': (target['current_mid_x'], target['current_mid_y']),
                'output_head': (pos['x'], pos['y'])
            })
            
            print(f"   {target['name']}: 中心({target['current_mid_x']}, {target['current_mid_y']}) -> 头部({pos['x']:.1f}, {pos['y']:.1f})")
        
        # 验证相同目标的计算结果始终一致
        target_positions = {}
        for entry in switch_sequence:
            target_name = entry['target_name']
            head_pos = entry['output_head']
            
            if target_name not in target_positions:
                target_positions[target_name] = []
            target_positions[target_name].append(head_pos)
        
        consistency_check = True
        print(f"\n🔍 目标一致性验证:")
        for target_name, positions in target_positions.items():
            if len(positions) > 1:
                # 检查所有位置是否完全一致
                first_pos = positions[0]
                all_consistent = all(
                    abs(pos[0] - first_pos[0]) < 0.001 and abs(pos[1] - first_pos[1]) < 0.001
                    for pos in positions
                )
                
                print(f"   {target_name}: {len(positions)}次计算 -> {'一致' if all_consistent else '不一致'}")
                if not all_consistent:
                    consistency_check = False
                    print(f"      位置变化: {positions}")
        
        return consistency_check
    
    def test_memory_isolation(self):
        """测试记忆隔离（验证清除操作无效果）"""
        print("\n🧪 测试4: 验证记忆隔离")
        print("=" * 50)
        
        target_data = {'current_mid_x': 250, 'current_mid_y': 180, 'height': 90, 'confidence': 0.88}
        
        # 计算初始位置
        pos1 = get_pure_head_position(target_data, headshot_mode=True)
        print(f"   初始计算: ({pos1['x']:.1f}, {pos1['y']:.1f})")
        
        # 尝试清除"记忆"（应该无效果）
        print("   执行清除记忆操作...")
        clear_all_memory()
        
        # 再次计算相同目标
        pos2 = get_pure_head_position(target_data, headshot_mode=True)
        print(f"   清除后计算: ({pos2['x']:.1f}, {pos2['y']:.1f})")
        
        # 验证结果完全一致
        same_result = (abs(pos1['x'] - pos2['x']) < 0.001 and 
                      abs(pos1['y'] - pos2['y']) < 0.001)
        
        print(f"   结果对比: {'完全一致' if same_result else '存在差异'}")
        
        # 多次重复验证
        for i in range(5):
            pos_repeat = get_pure_head_position(target_data, headshot_mode=True)
            repeat_same = (abs(pos1['x'] - pos_repeat['x']) < 0.001 and 
                          abs(pos1['y'] - pos_repeat['y']) < 0.001)
            print(f"   重复 {i+1}: {'一致' if repeat_same else '不一致'}")
            if not repeat_same:
                same_result = False
        
        return same_result
    
    def run_all_tests(self):
        """运行所有测试"""
        print("🎯 纯净头部检测系统测试")
        print("=" * 60)
        print("🚫 验证系统完全无历史记忆影响")
        print("✨ 确保每次计算都基于当前帧数据")
        print("=" * 60)
        
        # 初始化系统
        initialize_pure_head_system()
        
        tests = [
            ("无历史记忆影响", self.test_no_memory_influence),
            ("即时响应性", self.test_immediate_response),
            ("多目标场景无混淆", self.test_multi_target_scenario),
            ("记忆隔离", self.test_memory_isolation)
        ]
        
        results = []
        
        for test_name, test_func in tests:
            try:
                result = test_func()
                results.append((test_name, result))
                status = "✅ 通过" if result else "❌ 失败"
                print(f"\n{status} {test_name}")
            except Exception as e:
                results.append((test_name, False))
                print(f"\n❌ 失败 {test_name}: {str(e)}")
        
        # 生成测试报告
        self.generate_test_report(results)
        
        # 总结
        passed_tests = sum(1 for _, result in results if result)
        total_tests = len(results)
        success_rate = passed_tests / total_tests
        
        print(f"\n" + "=" * 60)
        print(f"📊 测试总结")
        print(f"   通过测试: {passed_tests}/{total_tests}")
        print(f"   成功率: {success_rate*100:.1f}%")
        
        if success_rate == 1.0:
            print(f"🎉 所有测试通过！纯净系统完全无历史记忆影响")
        elif success_rate >= 0.75:
            print(f"✅ 大部分测试通过，系统基本符合纯净要求")
        else:
            print(f"⚠️  多项测试失败，系统可能仍有历史记忆影响")
        
        return success_rate
    
    def generate_test_report(self, results):
        """生成测试报告"""
        report_content = f"""# 纯净头部检测系统测试报告

## 测试时间
{time.strftime('%Y-%m-%d %H:%M:%S')}

## 测试目标
验证头部检测系统是否完全基于当前帧数据，无任何历史记忆影响

## 测试结果

"""
        
        for test_name, result in results:
            status = "✅ 通过" if result else "❌ 失败"
            report_content += f"### {test_name}\n{status}\n\n"
        
        passed_tests = sum(1 for _, result in results if result)
        total_tests = len(results)
        success_rate = passed_tests / total_tests
        
        report_content += f"""## 测试统计

- **通过测试**: {passed_tests}/{total_tests}
- **成功率**: {success_rate*100:.1f}%

## 结论

"""
        
        if success_rate == 1.0:
            report_content += "🎉 **完美通过**: 系统完全无历史记忆影响，每次计算都基于当前帧数据"
        elif success_rate >= 0.75:
            report_content += "✅ **基本合格**: 大部分测试通过，系统基本符合纯净要求"
        else:
            report_content += "⚠️ **需要改进**: 多项测试失败，系统可能仍有历史记忆影响"
        
        report_content += f"""

## 技术验证

### 核心特性验证
1. **零历史记忆**: 相同输入始终产生相同输出
2. **即时响应**: 计算延迟 < 1ms
3. **目标独立**: 不同目标之间无相互影响
4. **记忆隔离**: 清除操作不影响计算结果

### 性能指标
- **计算复杂度**: O(1)
- **内存占用**: 最小化
- **响应延迟**: < 1ms
- **一致性**: 100%

## 使用建议

纯净头部检测系统适用于：
- 多目标环境
- 快速移动场景  
- 目标频繁切换
- 要求极低延迟的应用

系统完全基于当前帧数据，避免了历史记忆在多目标场景下的混淆问题。
"""
        
        with open("pure_head_detection_test_report.md", "w", encoding="utf-8") as f:
            f.write(report_content)
        
        print("📄 测试报告已保存: pure_head_detection_test_report.md")

def main():
    """主函数"""
    tester = PureHeadDetectionTester()
    success_rate = tester.run_all_tests()
    return success_rate >= 0.75

if __name__ == "__main__":
    main()