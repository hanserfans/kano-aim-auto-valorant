#!/usr/bin/env python3
"""
测试 main_onnx.py 中的点击逻辑
模拟自动射击触发时的Arduino点击调用
"""

import sys
import os

# 添加项目路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# 导入必要的模块
try:
    from arduino_mouse_driver import ArduinoMouseDriver
    print("[INFO] Arduino驱动导入成功")
    ARDUINO_AVAILABLE = True
except ImportError as e:
    print(f"[ERROR] Arduino驱动导入失败: {e}")
    ARDUINO_AVAILABLE = False
    sys.exit(1)

def test_main_onnx_click_logic():
    """测试main_onnx.py中的点击逻辑"""
    print("=== 测试 main_onnx.py 点击逻辑 ===")
    
    # 初始化Arduino驱动（模拟main_onnx.py的初始化）
    arduino_driver = ArduinoMouseDriver()
    arduino_driver.connect()
    
    if not arduino_driver.is_arduino_connected:
        print("[ERROR] Arduino连接失败")
        return False
    
    print(f"[SUCCESS] Arduino连接成功: {arduino_driver.arduino_serial.port}")
    
    # 模拟main_onnx.py中的click_mouse函数
    def click_mouse(button='left'):
        """模拟main_onnx.py中的click_mouse函数"""
        print(f"\n[DEBUG] 调用click_mouse(button='{button}')")
        
        try:
            if ARDUINO_AVAILABLE and arduino_driver:
                # 优先使用Arduino驱动 - 转换参数格式
                arduino_button_map = {
                    'left': 'L',
                    'right': 'R', 
                    'middle': 'M'
                }
                arduino_button = arduino_button_map.get(button, 'L')
                print(f"[DEBUG] 参数映射: '{button}' -> '{arduino_button}'")
                
                result = arduino_driver.click_mouse(arduino_button)
                print(f"[DEBUG] Arduino驱动返回结果: {result}")
                
                if result.get('success', False):
                    print(f"[DEBUG] Arduino点击成功: {button} -> {arduino_button}")
                    return True
                else:
                    print(f"[WARNING] Arduino点击失败: {result.get('error', 'Unknown error')}")
                    return False
        except Exception as e:
            print(f"[ERROR] click_mouse异常: {e}")
            return False
    
    # 模拟auto_fire函数中的点击调用
    def test_auto_fire():
        """模拟auto_fire函数"""
        print(f"\n=== 模拟auto_fire函数 ===")
        autoFireKey = "left_click"  # 来自config.py
        autoFireShots = 2           # 来自config.py
        
        print(f"[DEBUG] autoFireKey: {autoFireKey}")
        print(f"[DEBUG] autoFireShots: {autoFireShots}")
        
        for i in range(autoFireShots):
            print(f"\n[DEBUG] 执行第 {i+1} 次射击")
            
            if autoFireKey == "left_click":
                success = click_mouse("left")
                print(f"[DEBUG] 左键点击结果: {success}")
            elif autoFireKey == "right_click":
                success = click_mouse("right")
                print(f"[DEBUG] 右键点击结果: {success}")
            else:
                print(f"[DEBUG] 非鼠标按键: {autoFireKey}")
    
    # 执行测试
    test_auto_fire()
    
    # 关闭连接
    arduino_driver.close()
    print("\n[INFO] 测试完成")

if __name__ == "__main__":
    test_main_onnx_click_logic()