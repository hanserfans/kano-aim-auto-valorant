"""
瞄准偏移测试脚本
验证准星位置是否需要考虑瞄准偏移

问题分析：
1. head_y_320 = yMid - headshot_offset_320  (头部位置已经减去了0.38偏移)
2. crosshair_y_320 = 160  (准星位置是屏幕中心)
3. mouseMove_y = head_y_320 - crosshair_y_320

但是，如果我们想要瞄准头部，准星也应该考虑瞄准偏移！
"""

def test_aiming_logic():
    """测试瞄准逻辑"""
    print("🎯 瞄准偏移逻辑测试")
    print("=" * 60)
    
    # 模拟一个目标
    target_mid_x = 200  # 目标中心X
    target_mid_y = 100  # 目标中心Y  
    box_height = 80     # 目标框高度
    
    # 准星位置（屏幕中心）
    crosshair_x = 160   # 320/2
    crosshair_y = 160   # 320/2
    
    print(f"📍 测试场景:")
    print(f"   目标中心: ({target_mid_x}, {target_mid_y})")
    print(f"   目标框高度: {box_height}")
    print(f"   准星位置: ({crosshair_x}, {crosshair_y})")
    print()
    
    # 当前系统的计算方式
    print("🔧 当前系统计算:")
    headshot_offset = box_height * 0.38
    head_x = target_mid_x
    head_y = target_mid_y - headshot_offset  # 头部位置
    
    mouseMove_x = head_x - crosshair_x
    mouseMove_y = head_y - crosshair_y
    
    print(f"   1. 计算头部位置: head_y = {target_mid_y} - {headshot_offset:.1f} = {head_y:.1f}")
    print(f"   2. 计算鼠标移动: mouseMove_y = {head_y:.1f} - {crosshair_y} = {mouseMove_y:.1f}")
    print(f"   3. 移动方向: {'上' if mouseMove_y < 0 else '下' if mouseMove_y > 0 else '无Y移动'}")
    print()
    
    # 分析问题
    print("🤔 逻辑分析:")
    print(f"   目标在准星{'上方' if target_mid_y < crosshair_y else '下方' if target_mid_y > crosshair_y else '同一水平线'}")
    print(f"   头部在目标中心上方{headshot_offset:.1f}像素")
    print(f"   头部实际位置: {head_y:.1f}")
    print(f"   准星位置: {crosshair_y}")
    print(f"   头部相对准星: {'上方' if head_y < crosshair_y else '下方' if head_y > crosshair_y else '同一水平线'}")
    print()
    
    # 正确的瞄准逻辑
    print("✅ 正确的瞄准逻辑:")
    print("   方案1: 准星位置也考虑瞄准偏移")
    crosshair_y_with_offset = crosshair_y - headshot_offset  # 准星也向上偏移
    mouseMove_y_corrected1 = target_mid_y - crosshair_y_with_offset
    print(f"   准星偏移位置: {crosshair_y} - {headshot_offset:.1f} = {crosshair_y_with_offset:.1f}")
    print(f"   鼠标移动: {target_mid_y} - {crosshair_y_with_offset:.1f} = {mouseMove_y_corrected1:.1f}")
    print()
    
    print("   方案2: 直接使用目标中心 - 准星中心")
    mouseMove_y_corrected2 = target_mid_y - crosshair_y
    print(f"   鼠标移动: {target_mid_y} - {crosshair_y} = {mouseMove_y_corrected2:.1f}")
    print()
    
    # 比较结果
    print("📊 结果比较:")
    print(f"   当前系统: {mouseMove_y:.1f} ({'上' if mouseMove_y < 0 else '下' if mouseMove_y > 0 else '无'})")
    print(f"   方案1(准星偏移): {mouseMove_y_corrected1:.1f} ({'上' if mouseMove_y_corrected1 < 0 else '下' if mouseMove_y_corrected1 > 0 else '无'})")
    print(f"   方案2(目标中心): {mouseMove_y_corrected2:.1f} ({'上' if mouseMove_y_corrected2 < 0 else '下' if mouseMove_y_corrected2 > 0 else '无'})")
    print()
    
    # 推荐方案
    print("💡 推荐修复方案:")
    print("   问题根源: 头部位置已经应用了偏移，但准星位置没有")
    print("   解决方案: 准星位置也应该考虑相同的瞄准偏移")
    print("   修复代码:")
    print("   ```python")
    print("   # 当前错误的计算")
    print("   # mouseMove = [head_x_320 - crosshair_x_320, head_y_320 - crosshair_y_320]")
    print("   ")
    print("   # 正确的计算")
    print("   crosshair_x_320_adjusted = crosshair_x_320")
    print("   crosshair_y_320_adjusted = crosshair_y_320 - headshot_offset_320")
    print("   mouseMove = [head_x_320 - crosshair_x_320_adjusted, head_y_320 - crosshair_y_320_adjusted]")
    print("   ```")

def test_multiple_scenarios():
    """测试多种场景"""
    print("\n" + "=" * 60)
    print("🎮 多场景测试")
    print("=" * 60)
    
    scenarios = [
        {"name": "目标在准星上方", "target_y": 80, "box_height": 60},
        {"name": "目标在准星下方", "target_y": 240, "box_height": 60},
        {"name": "目标与准星同高", "target_y": 160, "box_height": 60},
        {"name": "近距离大目标", "target_y": 160, "box_height": 120},
    ]
    
    crosshair_y = 160
    
    for scenario in scenarios:
        print(f"\n📍 {scenario['name']}:")
        target_y = scenario['target_y']
        box_height = scenario['box_height']
        headshot_offset = box_height * 0.38
        
        # 当前系统
        head_y = target_y - headshot_offset
        mouseMove_current = head_y - crosshair_y
        
        # 修复后
        crosshair_y_adjusted = crosshair_y - headshot_offset
        mouseMove_fixed = target_y - crosshair_y_adjusted
        
        print(f"   目标中心Y: {target_y}, 头部偏移: {headshot_offset:.1f}")
        print(f"   当前系统移动: {mouseMove_current:.1f}")
        print(f"   修复后移动: {mouseMove_fixed:.1f}")
        print(f"   差异: {abs(mouseMove_current - mouseMove_fixed):.1f}像素")

if __name__ == "__main__":
    test_aiming_logic()
    test_multiple_scenarios()
    
    print("\n🔧 总结:")
    print("1. 当前系统的问题: 头部位置应用了偏移，但准星位置没有")
    print("2. 这导致瞄准不准确，特别是在不同距离的目标上")
    print("3. 修复方案: 准星位置也应该考虑相同的瞄准偏移")
    print("4. 这样可以确保鼠标移动直接指向目标的头部位置")