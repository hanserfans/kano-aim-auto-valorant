"""
测试修复后的G-Hub实现
"""
import sys
import os
import time
import ctypes

def get_cursor_position():
    """获取当前鼠标光标位置"""
    class POINT(ctypes.Structure):
        _fields_ = [("x", ctypes.c_long), ("y", ctypes.c_long)]
    
    point = POINT()
    ctypes.windll.user32.GetCursorPos(ctypes.byref(point))
    return point.x, point.y

def main():
    print("=== 测试修复后的G-Hub实现 ===")
    
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'mouse_driver'))
        from MouseMove import ghub_move, initialize_mouse, close_mouse
        print("✓ 成功导入修复后的MouseMove模块")
    except ImportError as e:
        print(f"✗ 导入失败: {e}")
        return
    
    # 初始化鼠标
    print("\n初始化G-Hub鼠标...")
    if not initialize_mouse():
        print("✗ G-Hub鼠标初始化失败")
        return
    print("✓ G-Hub鼠标初始化成功")
    
    time.sleep(1)
    
    # 测试1: 基本移动
    print("\n=== 测试1: 基本移动 ===")
    initial_x, initial_y = get_cursor_position()
    print(f"初始位置: ({initial_x}, {initial_y})")
    
    print("执行: ghub_move(10, 10)")
    ghub_move(10, 10)
    time.sleep(0.5)
    
    new_x, new_y = get_cursor_position()
    print(f"移动后位置: ({new_x}, {new_y})")
    dx, dy = new_x - initial_x, new_y - initial_y
    print(f"实际位移: ({dx}, {dy})")
    
    # 测试2: 连续移动
    print("\n=== 测试2: 连续移动 ===")
    total_movement = 0
    for i in range(5):
        before_x, before_y = get_cursor_position()
        print(f"步骤{i+1}: 位置({before_x}, {before_y})")
        
        ghub_move(5, 0)  # 向右移动5像素
        time.sleep(0.2)
        
        after_x, after_y = get_cursor_position()
        step_dx = after_x - before_x
        step_dy = after_y - before_y
        total_movement += abs(step_dx) + abs(step_dy)
        print(f"  -> 移动到({after_x}, {after_y}), 位移({step_dx}, {step_dy})")
    
    # 测试3: 大幅移动
    print("\n=== 测试3: 大幅移动 ===")
    before_x, before_y = get_cursor_position()
    print(f"大移动前位置: ({before_x}, {before_y})")
    
    print("执行: ghub_move(50, 50)")
    ghub_move(50, 50)
    time.sleep(0.5)
    
    after_x, after_y = get_cursor_position()
    big_dx = after_x - before_x
    big_dy = after_y - before_y
    total_movement += abs(big_dx) + abs(big_dy)
    print(f"大移动后位置: ({after_x}, {after_y})")
    print(f"大移动位移: ({big_dx}, {big_dy})")
    
    # 测试4: 负值移动
    print("\n=== 测试4: 负值移动 ===")
    before_x, before_y = get_cursor_position()
    print(f"负移动前位置: ({before_x}, {before_y})")
    
    print("执行: ghub_move(-30, -30)")
    ghub_move(-30, -30)
    time.sleep(0.5)
    
    after_x, after_y = get_cursor_position()
    neg_dx = after_x - before_x
    neg_dy = after_y - before_y
    total_movement += abs(neg_dx) + abs(neg_dy)
    print(f"负移动后位置: ({after_x}, {after_y})")
    print(f"负移动位移: ({neg_dx}, {neg_dy})")
    
    # 关闭鼠标
    close_mouse()
    print("\n✓ G-Hub鼠标已关闭")
    
    # 总结
    print("\n=== 测试总结 ===")
    print(f"总移动量: {total_movement}")
    if total_movement > 50:
        print("✓ 修复成功！G-Hub实现工作正常")
    elif total_movement > 0:
        print("⚠️  部分有效，但移动量较小")
    else:
        print("✗ 修复失败，仍然无效")
    
    # 与原始实现对比
    print(f"基本移动位移: ({dx}, {dy})")
    print(f"大移动位移: ({big_dx}, {big_dy})")
    print(f"负移动位移: ({neg_dx}, {neg_dy})")

if __name__ == "__main__":
    main()