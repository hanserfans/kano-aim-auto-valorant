"""
直接使用原始g-input库测试鼠标移动
"""
import sys
import os
import time
import ctypes

# 添加g-input路径
g_input_path = os.path.join(os.path.dirname(__file__), 'mouse_driver', 'g-input-main', 'g-input-main')
sys.path.insert(0, g_input_path)

def get_cursor_position():
    """获取当前鼠标光标位置"""
    class POINT(ctypes.Structure):
        _fields_ = [("x", ctypes.c_long), ("y", ctypes.c_long)]
    
    point = POINT()
    ctypes.windll.user32.GetCursorPos(ctypes.byref(point))
    return point.x, point.y

def main():
    print("=== 原始G-Input库测试 ===")
    
    try:
        import mouse as GHUB
        print("✓ 成功导入原始mouse模块")
    except ImportError as e:
        print(f"✗ 导入失败: {e}")
        return
    
    # 初始化鼠标
    print("初始化G-Hub鼠标...")
    if not GHUB.mouse_open():
        print("✗ G-Hub鼠标初始化失败")
        return
    print("✓ G-Hub鼠标初始化成功")
    
    time.sleep(1)
    
    # 测试1: 小幅移动
    print("\n=== 测试1: 小幅移动 ===")
    initial_x, initial_y = get_cursor_position()
    print(f"初始位置: ({initial_x}, {initial_y})")
    
    print("执行: GHUB.mouse_move(0, 10, 10, 0)")
    GHUB.mouse_move(0, 10, 10, 0)  # button=0, x=10, y=10, wheel=0
    time.sleep(0.5)
    
    new_x, new_y = get_cursor_position()
    print(f"移动后位置: ({new_x}, {new_y})")
    dx, dy = new_x - initial_x, new_y - initial_y
    print(f"实际位移: ({dx}, {dy})")
    
    # 测试2: 连续移动
    print("\n=== 测试2: 连续移动 ===")
    for i in range(5):
        before_x, before_y = get_cursor_position()
        print(f"步骤{i+1}: 位置({before_x}, {before_y})")
        
        GHUB.mouse_move(0, 5, 0, 0)  # 向右移动5像素
        time.sleep(0.2)
        
        after_x, after_y = get_cursor_position()
        step_dx = after_x - before_x
        step_dy = after_y - before_y
        print(f"  -> 移动到({after_x}, {after_y}), 位移({step_dx}, {step_dy})")
    
    # 测试3: 大幅移动
    print("\n=== 测试3: 大幅移动 ===")
    before_x, before_y = get_cursor_position()
    print(f"大移动前位置: ({before_x}, {before_y})")
    
    print("执行: GHUB.mouse_move(0, 50, 50, 0)")
    GHUB.mouse_move(0, 50, 50, 0)
    time.sleep(0.5)
    
    after_x, after_y = get_cursor_position()
    big_dx = after_x - before_x
    big_dy = after_y - before_y
    print(f"大移动后位置: ({after_x}, {after_y})")
    print(f"大移动位移: ({big_dx}, {big_dy})")
    
    # 测试4: 负值移动
    print("\n=== 测试4: 负值移动 ===")
    before_x, before_y = get_cursor_position()
    print(f"负移动前位置: ({before_x}, {before_y})")
    
    print("执行: GHUB.mouse_move(0, -30, -30, 0)")
    GHUB.mouse_move(0, -30, -30, 0)
    time.sleep(0.5)
    
    after_x, after_y = get_cursor_position()
    neg_dx = after_x - before_x
    neg_dy = after_y - before_y
    print(f"负移动后位置: ({after_x}, {after_y})")
    print(f"负移动位移: ({neg_dx}, {neg_dy})")
    
    # 关闭鼠标
    GHUB.mouse_close()
    print("\n✓ G-Hub鼠标已关闭")
    
    print("\n=== 测试总结 ===")
    total_movements = abs(dx) + abs(dy) + abs(big_dx) + abs(big_dy) + abs(neg_dx) + abs(neg_dy)
    if total_movements > 20:
        print("✓ 原始G-Input库工作正常")
    elif total_movements > 0:
        print("⚠️  原始G-Input库有轻微效果")
    else:
        print("✗ 原始G-Input库也无效")

if __name__ == "__main__":
    main()