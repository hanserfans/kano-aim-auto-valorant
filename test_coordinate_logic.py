"""
坐标逻辑测试脚本
用于验证瞄准计算的坐标逻辑是否正确

测试场景：
1. 目标在准星右侧 -> 应该向右移动
2. 目标在准星左侧 -> 应该向左移动  
3. 目标在准星下方 -> 应该向下移动
4. 目标在准星上方 -> 应该向上移动
"""

def test_coordinate_logic():
    """测试坐标计算逻辑"""
    print("🧮 坐标计算逻辑测试")
    print("=" * 50)
    
    # 320坐标系下的准星位置（屏幕中心）
    crosshair_x_320 = 160  # 320/2
    crosshair_y_320 = 160  # 320/2
    
    print(f"准星位置 (320坐标系): ({crosshair_x_320}, {crosshair_y_320})")
    print()
    
    # 测试用例：不同位置的目标头部
    test_cases = [
        # (head_x, head_y, 预期方向描述)
        (200, 160, "目标在准星右侧 -> 应该向右移动"),
        (120, 160, "目标在准星左侧 -> 应该向左移动"),
        (160, 200, "目标在准星下方 -> 应该向下移动"),
        (160, 120, "目标在准星上方 -> 应该向上移动"),
        (200, 200, "目标在准星右下 -> 应该向右下移动"),
        (120, 120, "目标在准星左上 -> 应该向左上移动"),
        (200, 120, "目标在准星右上 -> 应该向右上移动"),
        (120, 200, "目标在准星左下 -> 应该向左下移动"),
    ]
    
    for head_x, head_y, description in test_cases:
        print(f"📍 {description}")
        print(f"   头部位置: ({head_x}, {head_y})")
        
        # 计算鼠标移动量（当前系统的计算方式）
        mouseMove_x = head_x - crosshair_x_320
        mouseMove_y = head_y - crosshair_y_320
        
        print(f"   鼠标移动计算: ({head_x} - {crosshair_x_320}, {head_y} - {crosshair_y_320}) = ({mouseMove_x}, {mouseMove_y})")
        
        # 分析移动方向
        direction_x = "右" if mouseMove_x > 0 else "左" if mouseMove_x < 0 else "无X移动"
        direction_y = "下" if mouseMove_y > 0 else "上" if mouseMove_y < 0 else "无Y移动"
        
        actual_direction = f"{direction_x}+{direction_y}" if mouseMove_x != 0 or mouseMove_y != 0 else "无移动"
        
        print(f"   实际移动方向: {actual_direction}")
        
        # 判断是否符合预期
        expected_correct = True
        if "右" in description and mouseMove_x <= 0:
            expected_correct = False
        elif "左" in description and mouseMove_x >= 0:
            expected_correct = False
        elif "下" in description and mouseMove_y <= 0:
            expected_correct = False
        elif "上" in description and mouseMove_y >= 0:
            expected_correct = False
        
        result = "✅ 正确" if expected_correct else "❌ 错误"
        print(f"   逻辑验证: {result}")
        print()
    
    print("🔍 坐标系分析:")
    print("- 320坐标系: 左上角(0,0), 右下角(320,320)")
    print("- 准星位置: 屏幕中心(160,160)")
    print("- X轴: 0(左) -> 320(右)")
    print("- Y轴: 0(上) -> 320(下)")
    print()
    print("📐 移动计算公式: mouseMove = head_position - crosshair_position")
    print("- 当目标在准星右侧时: head_x > crosshair_x -> mouseMove_x > 0 -> 向右移动 ✅")
    print("- 当目标在准星左侧时: head_x < crosshair_x -> mouseMove_x < 0 -> 向左移动 ✅")
    print("- 当目标在准星下方时: head_y > crosshair_y -> mouseMove_y > 0 -> 向下移动 ✅")
    print("- 当目标在准星上方时: head_y < crosshair_y -> mouseMove_y < 0 -> 向上移动 ✅")
    print()
    print("🎯 结论: 坐标计算逻辑理论上是正确的")

def test_real_world_scenario():
    """测试真实世界场景"""
    print("\n" + "=" * 50)
    print("🎮 真实场景测试")
    print("=" * 50)
    
    # 模拟一些真实的检测结果
    scenarios = [
        {
            "name": "敌人在屏幕右上角",
            "head_x": 250,
            "head_y": 80,
            "expected": "应该向右上移动"
        },
        {
            "name": "敌人在屏幕左下角", 
            "head_x": 80,
            "head_y": 250,
            "expected": "应该向左下移动"
        },
        {
            "name": "敌人稍微偏右",
            "head_x": 180,
            "head_y": 155,
            "expected": "应该向右移动"
        }
    ]
    
    crosshair_x = 160
    crosshair_y = 160
    
    for scenario in scenarios:
        print(f"🎯 场景: {scenario['name']}")
        print(f"   头部位置: ({scenario['head_x']}, {scenario['head_y']})")
        print(f"   准星位置: ({crosshair_x}, {crosshair_y})")
        
        move_x = scenario['head_x'] - crosshair_x
        move_y = scenario['head_y'] - crosshair_y
        
        print(f"   计算移动: ({move_x}, {move_y})")
        print(f"   预期结果: {scenario['expected']}")
        
        # 分析实际方向
        actual_directions = []
        if move_x > 0:
            actual_directions.append("右")
        elif move_x < 0:
            actual_directions.append("左")
        
        if move_y > 0:
            actual_directions.append("下")
        elif move_y < 0:
            actual_directions.append("上")
        
        actual_result = "+".join(actual_directions) if actual_directions else "无移动"
        print(f"   实际结果: 向{actual_result}移动")
        print()

if __name__ == "__main__":
    test_coordinate_logic()
    test_real_world_scenario()
    
    print("\n🔧 如果鼠标移动方向仍然错误，可能的原因：")
    print("1. 鼠标移动执行函数中的坐标转换错误")
    print("2. Win32 API调用时的参数符号错误")
    print("3. 屏幕坐标系与游戏坐标系不一致")
    print("4. 鼠标敏感度或DPI设置影响")
    print("5. 游戏内鼠标设置（反转Y轴等）")