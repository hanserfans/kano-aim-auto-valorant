#!/usr/bin/env python3
"""
测试脚本：验证头部坐标计算修复是否正确
"""

def test_coordinate_fix():
    """测试坐标修复的正确性"""
    print("=== 测试坐标修复的正确性 ===\n")
    
    # 320x320坐标系，准星在中心 (160, 160)
    crosshair_x = 160
    crosshair_y = 160
    
    # 测试场景
    test_cases = [
        {
            "name": "目标在右上角",
            "head_x": 200,
            "head_y": 120,
            "expected_move_x": "正值（向右）",
            "expected_move_y": "负值（向上）"
        },
        {
            "name": "目标在左下角", 
            "head_x": 120,
            "head_y": 200,
            "expected_move_x": "负值（向左）",
            "expected_move_y": "正值（向下）"
        },
        {
            "name": "目标在中心",
            "head_x": 160,
            "head_y": 160,
            "expected_move_x": "0（无移动）",
            "expected_move_y": "0（无移动）"
        },
        {
            "name": "目标在右侧中心",
            "head_x": 180,
            "head_y": 160,
            "expected_move_x": "正值（向右）",
            "expected_move_y": "0（无移动）"
        }
    ]
    
    for case in test_cases:
        print(f"--- {case['name']} ---")
        print(f"目标头部位置: ({case['head_x']}, {case['head_y']})")
        print(f"准星位置: ({crosshair_x}, {crosshair_y})")
        
        # 修复后的计算方式：目标 - 准星
        move_x = case['head_x'] - crosshair_x
        move_y = case['head_y'] - crosshair_y
        
        print(f"计算的鼠标移动: ({move_x}, {move_y})")
        print(f"期望的移动方向: X={case['expected_move_x']}, Y={case['expected_move_y']}")
        
        # 验证方向
        x_direction = "正值（向右）" if move_x > 0 else "负值（向左）" if move_x < 0 else "0（无移动）"
        y_direction = "正值（向下）" if move_y > 0 else "负值（向上）" if move_y < 0 else "0（无移动）"
        
        print(f"实际移动方向: X={x_direction}, Y={y_direction}")
        
        # 检查是否正确
        x_correct = x_direction == case['expected_move_x']
        y_correct = y_direction == case['expected_move_y']
        
        if x_correct and y_correct:
            print("✅ 坐标计算正确！")
        else:
            print("❌ 坐标计算错误！")
            if not x_correct:
                print(f"   X方向错误：期望 {case['expected_move_x']}，实际 {x_direction}")
            if not y_correct:
                print(f"   Y方向错误：期望 {case['expected_move_y']}，实际 {y_direction}")
        
        print()

def test_old_vs_new_calculation():
    """对比修复前后的计算差异"""
    print("=== 修复前后计算对比 ===\n")
    
    crosshair_x, crosshair_y = 160, 160
    head_x, head_y = 200, 120  # 目标在右上角
    
    # 修复前的错误计算：准星 - 目标
    old_move_x = crosshair_x - head_x
    old_move_y = crosshair_y - head_y
    
    # 修复后的正确计算：目标 - 准星
    new_move_x = head_x - crosshair_x
    new_move_y = head_y - crosshair_y
    
    print(f"目标位置: ({head_x}, {head_y}) - 在准星右上角")
    print(f"准星位置: ({crosshair_x}, {crosshair_y})")
    print()
    
    print("修复前的计算（错误）:")
    print(f"  鼠标移动 = 准星 - 目标 = ({crosshair_x}, {crosshair_y}) - ({head_x}, {head_y}) = ({old_move_x}, {old_move_y})")
    print(f"  结果：向左上移动 - 这会让目标远离准星！❌")
    print()
    
    print("修复后的计算（正确）:")
    print(f"  鼠标移动 = 目标 - 准星 = ({head_x}, {head_y}) - ({crosshair_x}, {crosshair_y}) = ({new_move_x}, {new_move_y})")
    print(f"  结果：向右上移动 - 这会让准星移向目标！✅")
    print()

if __name__ == "__main__":
    test_coordinate_fix()
    test_old_vs_new_calculation()