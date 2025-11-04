"""
测试扳机系统的连发间隔功能
验证两发子弹之间的1秒间隔
"""

import time
import sys
import os

# 添加项目根目录到路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from auto_trigger_system import get_trigger_system

def test_shot_interval():
    """测试连发间隔功能"""
    print("🧪 测试扳机系统连发间隔功能")
    print("=" * 50)
    
    # 获取扳机系统
    trigger_system = get_trigger_system()
    
    # 启用扳机系统
    trigger_system.enabled = True
    print(f"✅ 扳机系统状态: {'启用' if trigger_system.enabled else '禁用'}")
    
    # 显示当前设置
    print(f"📊 当前设置:")
    print(f"   - 连发数量: {trigger_system.shots_per_trigger}发")
    print(f"   - 连发间隔: {trigger_system.shot_interval}秒")
    print(f"   - 对齐阈值: {trigger_system.alignment_threshold}像素")
    print(f"   - 冷却时间: {trigger_system.cooldown_duration}秒")
    
    # 设置测试参数
    trigger_system.set_alignment_threshold(1.0)  # 非常宽松的阈值，容易触发
    trigger_system.set_shots_per_trigger(2)  # 确保是2发
    trigger_system.set_shot_interval(1.0)  # 确保间隔是1秒
    
    print(f"\n🎯 测试参数设置完成:")
    print(f"   - 对齐阈值: {trigger_system.alignment_threshold}像素")
    print(f"   - 连发数量: {trigger_system.shots_per_trigger}发")
    print(f"   - 连发间隔: {trigger_system.shot_interval}秒")
    
    # 测试场景：完美对齐
    print(f"\n🔫 开始测试连发间隔...")
    print(f"   目标位置: (0.5, 0.5)")
    print(f"   准星位置: (0.5, 0.5)")
    print(f"   预期: 开火2发，中间间隔1秒")
    
    # 记录开始时间
    start_time = time.time()
    print(f"⏰ 开始时间: {time.strftime('%H:%M:%S', time.localtime(start_time))}")
    
    # 模拟检测到的目标中心点
    detection_center = (0.5, 0.5)
    
    # 执行测试
    fired = trigger_system.check_and_fire(0.5, 0.5, detection_center, 0.0)
    
    # 记录结束时间
    end_time = time.time()
    total_time = end_time - start_time
    
    print(f"⏰ 结束时间: {time.strftime('%H:%M:%S', time.localtime(end_time))}")
    print(f"⏱️ 总执行时间: {total_time:.2f}秒")
    
    # 检查结果
    if fired:
        print(f"✅ 测试结果: 成功开火")
        print(f"📈 预期时间: ~1.0秒 (1秒间隔)")
        print(f"📊 实际时间: {total_time:.2f}秒")
        
        # 判断时间是否合理（考虑一些执行开销）
        expected_min = 1.0  # 最少1秒（间隔时间）
        expected_max = 1.2  # 最多1.2秒（考虑执行开销）
        
        if expected_min <= total_time <= expected_max:
            print(f"🎉 时间测试通过: 间隔时间符合预期")
        else:
            print(f"⚠️ 时间测试异常: 实际时间超出预期范围 ({expected_min}-{expected_max}秒)")
    else:
        print(f"❌ 测试失败: 未能触发开火")
    
    # 显示统计信息
    status = trigger_system.get_status_info()
    print(f"\n📊 测试统计:")
    print(f"   总触发次数: {status['total_triggers']}")
    print(f"   总射击次数: {status['total_shots']}")
    print(f"   当前状态: {'冷却中' if status['is_on_cooldown'] else '待机'}")

def test_different_intervals():
    """测试不同的连发间隔设置"""
    print(f"\n🔧 测试不同连发间隔设置")
    print("=" * 50)
    
    trigger_system = get_trigger_system()
    
    # 测试不同的间隔时间
    intervals = [0.5, 1.0, 1.5, 2.0]
    
    for interval in intervals:
        print(f"\n⚙️ 设置连发间隔为: {interval}秒")
        trigger_system.set_shot_interval(interval)
        
        # 验证设置是否生效
        if trigger_system.shot_interval == interval:
            print(f"✅ 设置成功: {trigger_system.shot_interval}秒")
        else:
            print(f"❌ 设置失败: 期望{interval}秒, 实际{trigger_system.shot_interval}秒")
    
    # 恢复到1秒间隔
    trigger_system.set_shot_interval(1.0)
    print(f"\n🔄 已恢复到1秒间隔设置")

if __name__ == "__main__":
    try:
        # 运行连发间隔测试
        test_shot_interval()
        
        # 测试不同间隔设置
        test_different_intervals()
        
        print(f"\n✅ 所有测试完成")
        
    except KeyboardInterrupt:
        print(f"\n🛑 测试被用户中断")
    except Exception as e:
        print(f"\n❌ 测试过程中发生错误: {e}")
        import traceback
        traceback.print_exc()
    finally:
        print(f"\n👋 测试程序结束")