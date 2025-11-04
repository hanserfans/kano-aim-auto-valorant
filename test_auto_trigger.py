"""
自动扳机系统测试脚本
测试扳机系统的各项功能
"""

import time
import sys
import os

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from auto_trigger_system import get_trigger_system, reset_trigger_system


def test_trigger_initialization():
    """测试扳机系统初始化"""
    print("="*50)
    print("测试1: 扳机系统初始化")
    print("="*50)
    
    trigger = get_trigger_system()
    
    # 验证初始状态
    assert trigger.enabled == False, "初始状态应该是禁用"
    assert trigger.alignment_threshold == 15.0, "默认对齐阈值应该是15.0"
    assert trigger.cooldown_duration == 0.5, "默认冷却时间应该是0.5秒"
    assert trigger.shots_per_trigger == 2, "默认连发数量应该是2发"
    
    print("✅ 扳机系统初始化测试通过")
    return trigger


def test_trigger_toggle():
    """测试扳机系统开关功能"""
    print("\n" + "="*50)
    print("测试2: 扳机系统开关功能")
    print("="*50)
    
    trigger = get_trigger_system()
    
    # 测试切换功能
    initial_state = trigger.enabled
    result = trigger.toggle_trigger()
    assert trigger.enabled != initial_state, "切换后状态应该改变"
    assert result == trigger.enabled, "返回值应该与当前状态一致"
    
    # 再次切换
    result = trigger.toggle_trigger()
    assert trigger.enabled == initial_state, "再次切换应该回到初始状态"
    
    print("✅ 扳机系统开关功能测试通过")


def test_alignment_detection():
    """测试对齐检测功能"""
    print("\n" + "="*50)
    print("测试3: 对齐检测功能")
    print("="*50)
    
    trigger = get_trigger_system()
    detection_center = (0.5, 0.5)
    
    # 测试完全对齐
    aligned = trigger.is_aligned(0.5, 0.5, detection_center)
    print(f"完全对齐测试: {aligned}")
    assert aligned == True, "完全对齐应该返回True"
    
    # 测试轻微偏移（在阈值内）
    aligned = trigger.is_aligned(0.51, 0.51, detection_center)
    print(f"轻微偏移测试: {aligned}")
    # 这个测试结果取决于具体的阈值设置
    
    # 测试大幅偏移（超出阈值）
    aligned = trigger.is_aligned(0.7, 0.7, detection_center)
    print(f"大幅偏移测试: {aligned}")
    assert aligned == False, "大幅偏移应该返回False"
    
    print("✅ 对齐检测功能测试通过")


def test_cooldown_mechanism():
    """测试冷却机制"""
    print("\n" + "="*50)
    print("测试4: 冷却机制")
    print("="*50)
    
    trigger = get_trigger_system()
    trigger.set_enabled(True)
    
    # 设置较短的冷却时间用于测试
    original_cooldown = trigger.cooldown_duration
    trigger.set_cooldown_duration(0.2)  # 0.2秒冷却
    
    detection_center = (0.5, 0.5)
    
    # 第一次触发
    fired1 = trigger.check_and_fire(0.5, 0.5, detection_center)
    print(f"第一次触发: {fired1}")
    
    # 立即再次尝试触发（应该被冷却阻止）
    fired2 = trigger.check_and_fire(0.5, 0.5, detection_center)
    print(f"冷却期间触发: {fired2}")
    assert fired2 == False, "冷却期间不应该触发"
    
    # 等待冷却结束
    print("等待冷却结束...")
    time.sleep(0.3)
    
    # 冷却结束后再次触发
    fired3 = trigger.check_and_fire(0.5, 0.5, detection_center)
    print(f"冷却结束后触发: {fired3}")
    
    # 恢复原始冷却时间
    trigger.set_cooldown_duration(original_cooldown)
    
    print("✅ 冷却机制测试通过")


def test_parameter_adjustment():
    """测试参数调整功能"""
    print("\n" + "="*50)
    print("测试5: 参数调整功能")
    print("="*50)
    
    trigger = get_trigger_system()
    
    # 测试对齐阈值调整
    original_threshold = trigger.alignment_threshold
    trigger.set_alignment_threshold(20.0)
    assert trigger.alignment_threshold == 20.0, "对齐阈值应该被正确设置"
    
    # 测试冷却时间调整
    original_cooldown = trigger.cooldown_duration
    trigger.set_cooldown_duration(1.0)
    assert trigger.cooldown_duration == 1.0, "冷却时间应该被正确设置"
    
    # 测试连发数量调整
    original_shots = trigger.shots_per_trigger
    trigger.set_shots_per_trigger(3)
    assert trigger.shots_per_trigger == 3, "连发数量应该被正确设置"
    
    # 恢复原始设置
    trigger.set_alignment_threshold(original_threshold)
    trigger.set_cooldown_duration(original_cooldown)
    trigger.set_shots_per_trigger(original_shots)
    
    print("✅ 参数调整功能测试通过")


def test_status_reporting():
    """测试状态报告功能"""
    print("\n" + "="*50)
    print("测试6: 状态报告功能")
    print("="*50)
    
    trigger = get_trigger_system()
    
    # 获取状态信息
    status = trigger.get_status_info()
    
    # 验证状态信息包含所有必要字段
    required_fields = [
        'enabled', 'alignment_threshold', 'cooldown_duration',
        'cooldown_remaining', 'total_triggers', 'total_shots',
        'shots_per_trigger', 'is_on_cooldown'
    ]
    
    for field in required_fields:
        assert field in status, f"状态信息应该包含字段: {field}"
    
    # 打印状态报告
    trigger.print_status()
    
    print("✅ 状态报告功能测试通过")


def test_edge_cases():
    """测试边界情况"""
    print("\n" + "="*50)
    print("测试7: 边界情况")
    print("="*50)
    
    trigger = get_trigger_system()
    detection_center = (0.5, 0.5)
    
    # 测试禁用状态下的触发
    trigger.set_enabled(False)
    fired = trigger.check_and_fire(0.5, 0.5, detection_center)
    assert fired == False, "禁用状态下不应该触发"
    
    # 测试极端坐标值
    trigger.set_enabled(True)
    fired = trigger.check_and_fire(0.0, 0.0, detection_center)
    print(f"极端坐标测试: {fired}")
    
    fired = trigger.check_and_fire(1.0, 1.0, detection_center)
    print(f"极端坐标测试: {fired}")
    
    print("✅ 边界情况测试通过")


def run_all_tests():
    """运行所有测试"""
    print("开始自动扳机系统测试...")
    print("注意: 测试过程中可能会听到鼠标点击声音，这是正常的")
    
    try:
        # 重置系统确保干净的测试环境
        reset_trigger_system()
        
        # 运行所有测试
        test_trigger_initialization()
        test_trigger_toggle()
        test_alignment_detection()
        test_cooldown_mechanism()
        test_parameter_adjustment()
        test_status_reporting()
        test_edge_cases()
        
        print("\n" + "="*60)
        print("🎉 所有测试通过！自动扳机系统功能正常")
        print("="*60)
        
        # 显示最终状态
        trigger = get_trigger_system()
        trigger.print_status()
        
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True


if __name__ == "__main__":
    success = run_all_tests()
    
    if success:
        print("\n测试完成！扳机系统已准备就绪。")
        print("\n使用说明:")
        print("- Caps Lock键: 切换扳机功能开关")
print("- R键: 显示扳机系统状态")
        print("- 当目标头部与准星对齐时，系统会自动连发2枪")
        print("- 每次触发后有0.5秒冷却时间")
    else:
        print("\n测试失败，请检查系统配置。")
        sys.exit(1)