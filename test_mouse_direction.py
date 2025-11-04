"""
鼠标移动方向测试脚本
用于验证鼠标移动方向是否正确

测试逻辑：
1. 获取当前鼠标位置
2. 执行小幅度移动
3. 检查实际移动方向是否与预期一致
"""

import ctypes
from ctypes import wintypes
import time
import win32api
import win32con

class MouseDirectionTester:
    def __init__(self):
        self.user32 = ctypes.windll.user32
        
    def get_cursor_position(self):
        """获取当前鼠标位置"""
        point = wintypes.POINT()
        self.user32.GetCursorPos(ctypes.byref(point))
        return point.x, point.y
    
    def move_mouse_win32(self, dx, dy):
        """使用Win32 API移动鼠标"""
        win32api.mouse_event(win32con.MOUSEEVENTF_MOVE, int(dx), int(dy), 0, 0)
    
    def test_direction(self, dx, dy, expected_direction):
        """
        测试鼠标移动方向
        
        Args:
            dx: X轴移动量
            dy: Y轴移动量  
            expected_direction: 预期方向描述
        """
        print(f"\n🧪 测试移动: ({dx}, {dy}) - 预期: {expected_direction}")
        
        # 获取移动前位置
        before_x, before_y = self.get_cursor_position()
        print(f"移动前位置: ({before_x}, {before_y})")
        
        # 执行移动
        self.move_mouse_win32(dx, dy)
        time.sleep(0.1)  # 等待移动完成
        
        # 获取移动后位置
        after_x, after_y = self.get_cursor_position()
        print(f"移动后位置: ({after_x}, {after_y})")
        
        # 计算实际移动
        actual_dx = after_x - before_x
        actual_dy = after_y - before_y
        print(f"实际移动: ({actual_dx}, {actual_dy})")
        
        # 判断方向是否正确
        direction_correct = True
        actual_direction = []
        
        if actual_dx > 0:
            actual_direction.append("右")
        elif actual_dx < 0:
            actual_direction.append("左")
        else:
            actual_direction.append("X无移动")
            
        if actual_dy > 0:
            actual_direction.append("下")
        elif actual_dy < 0:
            actual_direction.append("上")
        else:
            actual_direction.append("Y无移动")
        
        actual_direction_str = "+".join(actual_direction)
        print(f"实际方向: {actual_direction_str}")
        
        # 检查方向是否符合预期
        if dx > 0 and actual_dx <= 0:
            direction_correct = False
        elif dx < 0 and actual_dx >= 0:
            direction_correct = False
        elif dy > 0 and actual_dy <= 0:
            direction_correct = False
        elif dy < 0 and actual_dy >= 0:
            direction_correct = False
        
        result = "✅ 正确" if direction_correct else "❌ 错误"
        print(f"方向测试: {result}")
        
        return direction_correct
    
    def run_comprehensive_test(self):
        """运行全面的方向测试"""
        print("🎯 鼠标移动方向测试开始")
        print("=" * 50)
        
        test_cases = [
            (50, 0, "向右"),
            (-50, 0, "向左"), 
            (0, 50, "向下"),
            (0, -50, "向上"),
            (30, 30, "右下"),
            (-30, -30, "左上"),
            (30, -30, "右上"),
            (-30, 30, "左下")
        ]
        
        correct_count = 0
        total_count = len(test_cases)
        
        initial_x, initial_y = self.get_cursor_position()
        print(f"测试起始位置: ({initial_x}, {initial_y})")
        
        for dx, dy, expected in test_cases:
            if self.test_direction(dx, dy, expected):
                correct_count += 1
            
            # 每次测试后稍作停顿
            time.sleep(0.5)
        
        # 恢复到初始位置
        current_x, current_y = self.get_cursor_position()
        restore_dx = initial_x - current_x
        restore_dy = initial_y - current_y
        if abs(restore_dx) > 5 or abs(restore_dy) > 5:
            print(f"\n🔄 恢复到初始位置...")
            self.move_mouse_win32(restore_dx, restore_dy)
        
        print("\n" + "=" * 50)
        print(f"📊 测试结果: {correct_count}/{total_count} 正确")
        print(f"成功率: {correct_count/total_count*100:.1f}%")
        
        if correct_count == total_count:
            print("🎉 所有方向测试通过！鼠标移动方向正确")
        else:
            print("⚠️  部分方向测试失败，需要检查鼠标移动逻辑")
        
        return correct_count == total_count

def main():
    """主函数"""
    print("🖱️  鼠标移动方向测试工具")
    print("此工具将测试鼠标移动的8个基本方向")
    print("请确保鼠标可以自由移动，不要在测试过程中手动移动鼠标")
    
    input("\n按回车键开始测试...")
    
    tester = MouseDirectionTester()
    success = tester.run_comprehensive_test()
    
    if not success:
        print("\n🔧 如果测试失败，可能的原因：")
        print("1. 鼠标移动方向计算错误")
        print("2. Win32 API调用参数错误")
        print("3. 坐标系方向定义不一致")
        print("4. 鼠标驱动或系统设置问题")

if __name__ == "__main__":
    main()