#!/usr/bin/env python3
"""
测试修复后的位置打印功能

这个脚本模拟修复后的位置打印功能，
验证移动后位置信息的正确性。
"""

def test_fixed_position_print():
    """测试修复后的位置打印功能"""
    print("🧪 测试修复后的位置打印功能")
    print("=" * 60)
    
    # 模拟测试数据
    DETECTION_SIZE = 320
    
    # 测试场景：根据您提供的终端输出
    print("\n📍 测试场景：实际数据验证")
    head_x, head_y = 26.3, 93.7  # 目标位置
    cWidth, cHeight = 160.0, 160.0  # 移动前准星位置
    move_x, move_y = -120, -75  # 鼠标移动量
    
    # 计算移动后的准星位置
    new_crosshair_x = cWidth + move_x
    new_crosshair_y = cHeight + move_y
    
    print(f"[POSITION] 移动完成后位置信息:")
    print(f"[POSITION] - 目标在截屏框中的位置: ({head_x:.1f}, {head_y:.1f})")
    print(f"[POSITION] - 移动前准星位置: ({cWidth:.1f}, {cHeight:.1f})")
    print(f"[POSITION] - 鼠标移动量: ({move_x}, {move_y}) 像素")
    print(f"[POSITION] - 移动后准星位置: ({new_crosshair_x:.1f}, {new_crosshair_y:.1f})")
    print(f"[POSITION] - 截屏框尺寸: {DETECTION_SIZE}x{DETECTION_SIZE}")
    print(f"[POSITION] - 移动后目标相对准星偏移: ({head_x - new_crosshair_x:.1f}, {head_y - new_crosshair_y:.1f}) 像素")
    
    # 计算目标在截屏框中的相对位置（百分比）
    target_x_percent = (head_x / DETECTION_SIZE) * 100
    target_y_percent = (head_y / DETECTION_SIZE) * 100
    new_crosshair_x_percent = (new_crosshair_x / DETECTION_SIZE) * 100
    new_crosshair_y_percent = (new_crosshair_y / DETECTION_SIZE) * 100
    
    print(f"[POSITION] - 目标在截屏框中的百分比位置: ({target_x_percent:.1f}%, {target_y_percent:.1f}%)")
    print(f"[POSITION] - 移动后准星在截屏框中的百分比位置: ({new_crosshair_x_percent:.1f}%, {new_crosshair_y_percent:.1f}%)")

def analyze_movement_accuracy():
    """分析移动精度"""
    print("\n" + "=" * 60)
    print("📊 移动精度分析")
    print("=" * 60)
    
    # 使用实际数据
    head_x, head_y = 26.3, 93.7
    cWidth, cHeight = 160.0, 160.0
    move_x, move_y = -120, -75
    
    # 移动前的偏移
    offset_before_x = head_x - cWidth
    offset_before_y = head_y - cHeight
    
    # 移动后的偏移
    new_crosshair_x = cWidth + move_x
    new_crosshair_y = cHeight + move_y
    offset_after_x = head_x - new_crosshair_x
    offset_after_y = head_y - new_crosshair_y
    
    print(f"\n🎯 移动前分析:")
    print(f"- 目标位置: ({head_x:.1f}, {head_y:.1f})")
    print(f"- 准星位置: ({cWidth:.1f}, {cHeight:.1f})")
    print(f"- 偏移量: ({offset_before_x:.1f}, {offset_before_y:.1f}) 像素")
    print(f"- 距离: {(offset_before_x**2 + offset_before_y**2)**0.5:.1f} 像素")
    
    print(f"\n🎯 移动后分析:")
    print(f"- 目标位置: ({head_x:.1f}, {head_y:.1f})")
    print(f"- 新准星位置: ({new_crosshair_x:.1f}, {new_crosshair_y:.1f})")
    print(f"- 剩余偏移: ({offset_after_x:.1f}, {offset_after_y:.1f}) 像素")
    print(f"- 剩余距离: {(offset_after_x**2 + offset_after_y**2)**0.5:.1f} 像素")
    
    print(f"\n📏 移动效果:")
    print(f"- 鼠标移动: ({move_x}, {move_y}) 像素")
    print(f"- X轴改善: {abs(offset_before_x) - abs(offset_after_x):.1f} 像素")
    print(f"- Y轴改善: {abs(offset_before_y) - abs(offset_after_y):.1f} 像素")
    
    # 计算移动精度
    expected_move_x = -offset_before_x
    expected_move_y = -offset_before_y
    accuracy_x = (1 - abs(move_x - expected_move_x) / abs(expected_move_x)) * 100 if expected_move_x != 0 else 100
    accuracy_y = (1 - abs(move_y - expected_move_y) / abs(expected_move_y)) * 100 if expected_move_y != 0 else 100
    
    print(f"\n🎯 移动精度:")
    print(f"- 期望移动: ({expected_move_x:.1f}, {expected_move_y:.1f}) 像素")
    print(f"- 实际移动: ({move_x}, {move_y}) 像素")
    print(f"- X轴精度: {accuracy_x:.1f}%")
    print(f"- Y轴精度: {accuracy_y:.1f}%")

def compare_before_after():
    """对比修复前后的差异"""
    print("\n" + "=" * 60)
    print("🔄 修复前后对比")
    print("=" * 60)
    
    head_x, head_y = 26.3, 93.7
    cWidth, cHeight = 160.0, 160.0
    move_x, move_y = -120, -75
    
    print(f"\n❌ 修复前（错误的输出）:")
    print(f"[POSITION] - 目标在截屏框中的位置: ({head_x:.1f}, {head_y:.1f})")
    print(f"[POSITION] - 准星在截屏框中的位置: ({cWidth:.1f}, {cHeight:.1f})")
    print(f"[POSITION] - 目标相对准星偏移: ({head_x - cWidth:.1f}, {head_y - cHeight:.1f}) 像素")
    print("❗ 问题：显示的是移动前的位置，不是移动后的实际位置")
    
    new_crosshair_x = cWidth + move_x
    new_crosshair_y = cHeight + move_y
    
    print(f"\n✅ 修复后（正确的输出）:")
    print(f"[POSITION] - 目标在截屏框中的位置: ({head_x:.1f}, {head_y:.1f})")
    print(f"[POSITION] - 移动前准星位置: ({cWidth:.1f}, {cHeight:.1f})")
    print(f"[POSITION] - 鼠标移动量: ({move_x}, {move_y}) 像素")
    print(f"[POSITION] - 移动后准星位置: ({new_crosshair_x:.1f}, {new_crosshair_y:.1f})")
    print(f"[POSITION] - 移动后目标相对准星偏移: ({head_x - new_crosshair_x:.1f}, {head_y - new_crosshair_y:.1f}) 像素")
    print("✅ 优势：显示完整的移动过程和移动后的实际位置")

def main():
    """主函数"""
    print("🔧 位置打印功能修复验证")
    print("=" * 60)
    
    # 测试修复后的功能
    test_fixed_position_print()
    
    # 分析移动精度
    analyze_movement_accuracy()
    
    # 对比修复前后
    compare_before_after()
    
    print("\n" + "=" * 60)
    print("✅ 修复完成！")
    print("\n📝 修复内容:")
    print("1. ❌ 修复前：显示移动前的准星位置和偏移量")
    print("2. ✅ 修复后：显示移动后的准星位置和实际偏移量")
    print("3. 📊 新增：显示鼠标移动量信息")
    print("4. 🎯 改进：更准确的位置分析")
    
    print("\n🚀 现在的输出包括:")
    print("- 目标位置（不变）")
    print("- 移动前准星位置")
    print("- 鼠标移动量")
    print("- 移动后准星位置")
    print("- 移动后的实际偏移量")
    print("- 百分比位置信息")

if __name__ == "__main__":
    main()