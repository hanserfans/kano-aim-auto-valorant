#!/usr/bin/env python3
"""
最终鼠标移动测试 - 确认桌面鼠标真实移动
"""

import sys
import os
import time

# 添加mouse_driver路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'mouse_driver'))

from ReliableMouseMove import get_driver, mouse_move, get_cursor_position, get_driver_status

def wait_for_user(message):
    """等待用户确认"""
    input(f"\n{message}\n按Enter继续...")

def test_visible_movements():
    """测试可见的鼠标移动"""
    print("🖱️  最终鼠标移动测试")
    print("=" * 50)
    
    # 显示驱动状态
    driver = get_driver()
    status = get_driver_status()
    print(f"当前驱动: {status['current_driver']}")
    print(f"G-Hub可用: {status['ghub_available']}")
    print(f"G-Hub启用: {status['ghub_enabled']}")
    
    wait_for_user("请观察你的鼠标光标，准备开始测试")
    
    # 获取起始位置
    start_x, start_y = get_cursor_position()
    print(f"\n起始位置: ({start_x}, {start_y})")
    
    # 测试1: 大幅度移动
    print("\n🔄 测试1: 大幅度移动")
    movements = [
        (200, 0, "向右200像素"),
        (0, 200, "向下200像素"), 
        (-200, 0, "向左200像素"),
        (0, -200, "向上200像素")
    ]
    
    for dx, dy, description in movements:
        print(f"  {description}...")
        before_x, before_y = get_cursor_position()
        
        if mouse_move(dx, dy):
            time.sleep(0.5)  # 给用户时间观察
            after_x, after_y = get_cursor_position()
            actual_dx = after_x - before_x
            actual_dy = after_y - before_y
            print(f"    ✓ 成功! 实际移动: ({actual_dx}, {actual_dy})")
        else:
            print(f"    ✗ 失败!")
        
        time.sleep(0.3)
    
    # 测试2: 圆形移动
    print("\n🔄 测试2: 圆形移动")
    wait_for_user("准备进行圆形移动测试")
    
    import math
    
    center_x, center_y = get_cursor_position()
    radius = 100
    steps = 16
    
    for i in range(steps + 1):
        angle = 2 * math.pi * i / steps
        target_x = center_x + int(radius * math.cos(angle))
        target_y = center_y + int(radius * math.sin(angle))
        
        current_x, current_y = get_cursor_position()
        dx = target_x - current_x
        dy = target_y - current_y
        
        mouse_move(dx, dy)
        time.sleep(0.1)
    
    print("    ✓ 圆形移动完成")
    
    # 测试3: 快速连续移动
    print("\n🔄 测试3: 快速连续小移动")
    wait_for_user("准备进行快速连续移动测试")
    
    for i in range(20):
        dx = 10 if i % 2 == 0 else -10
        dy = 5 if i % 4 < 2 else -5
        mouse_move(dx, dy)
        time.sleep(0.05)
    
    print("    ✓ 快速移动完成")
    
    # 返回起始位置
    print("\n🔄 返回起始位置")
    current_x, current_y = get_cursor_position()
    dx = start_x - current_x
    dy = start_y - current_y
    mouse_move(dx, dy)
    
    final_x, final_y = get_cursor_position()
    print(f"最终位置: ({final_x}, {final_y})")
    
    # 总结
    print("\n" + "=" * 50)
    print("🎉 测试完成!")
    print(f"使用的驱动: {status['current_driver']}")
    
    if abs(final_x - start_x) < 10 and abs(final_y - start_y) < 10:
        print("✅ 鼠标成功返回起始位置附近")
    else:
        print("⚠️  鼠标位置有偏差，但移动功能正常")
    
    print("\n如果你看到了鼠标在屏幕上移动，说明驱动工作正常！")

if __name__ == "__main__":
    try:
        test_visible_movements()
    except KeyboardInterrupt:
        print("\n\n测试被用户中断")
    except Exception as e:
        print(f"\n测试出错: {e}")
        import traceback
        traceback.print_exc()