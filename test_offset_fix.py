#!/usr/bin/env python3
"""
测试偏移量字典键修复
验证 coordinate_system 返回的字典结构
"""

import sys
import traceback

def test_coordinate_system():
    """测试坐标系统的字典结构"""
    print("=" * 50)
    print("坐标系统字典结构测试")
    print("=" * 50)
    
    try:
        # 导入坐标系统
        from coordinate_system import get_coordinate_system
        
        # 创建坐标系统实例
        coord_system = get_coordinate_system()
        
        # 测试 calculate_crosshair_to_target_offset 函数
        print("🔍 测试 calculate_crosshair_to_target_offset 函数...")
        
        # 使用测试数据
        test_head_x = 170.0
        test_head_y = 150.0
        
        offset_info = coord_system.calculate_crosshair_to_target_offset(test_head_x, test_head_y)
        
        print(f"✅ 函数调用成功")
        print(f"📊 返回的字典结构:")
        
        # 检查字典结构
        for key in offset_info.keys():
            print(f"  - {key}: {type(offset_info[key])}")
            if isinstance(offset_info[key], dict):
                for subkey in offset_info[key].keys():
                    print(f"    - {key}.{subkey}: {offset_info[key][subkey]}")
        
        # 测试我们修复的访问方式
        print(f"\n🎯 测试修复的访问方式:")
        try:
            offset_x = offset_info['pixel']['x']
            offset_y = offset_info['pixel']['y']
            print(f"✅ offset_x = offset_info['pixel']['x'] = {offset_x}")
            print(f"✅ offset_y = offset_info['pixel']['y'] = {offset_y}")
            
            # 测试其他可能用到的值
            pixel_distance = offset_info['pixel']['distance']
            angle_h = offset_info['angle']['h']
            angle_v = offset_info['angle']['v']
            
            print(f"✅ pixel_distance = {pixel_distance:.2f}")
            print(f"✅ angle_h = {angle_h:.2f}")
            print(f"✅ angle_v = {angle_v:.2f}")
            
            return True
            
        except KeyError as e:
            print(f"❌ 键访问错误: {e}")
            return False
            
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        traceback.print_exc()
        return False

def test_syntax_check():
    """检查语法是否正确"""
    print("\n" + "=" * 50)
    print("语法检查测试")
    print("=" * 50)
    
    try:
        import py_compile
        py_compile.compile('main_onnx.py', doraise=True)
        print("✅ main_onnx.py 语法检查通过")
        return True
    except SyntaxError as e:
        print(f"❌ 语法错误: {e}")
        return False
    except Exception as e:
        print(f"❌ 其他错误: {e}")
        return False

if __name__ == "__main__":
    print("🚀 开始测试偏移量字典键修复...")
    
    # 测试坐标系统
    coord_test = test_coordinate_system()
    
    # 测试语法
    syntax_test = test_syntax_check()
    
    print("\n" + "=" * 50)
    print("测试结果总结")
    print("=" * 50)
    
    if coord_test and syntax_test:
        print("🎉 所有测试通过！")
        print("✅ 坐标系统字典访问修复成功")
        print("✅ 语法检查通过")
        print("💡 现在可以重新运行 main_onnx.py 了")
    else:
        print("❌ 测试失败，需要进一步修复")
        if not coord_test:
            print("  - 坐标系统字典访问有问题")
        if not syntax_test:
            print("  - 语法检查失败")
    
    print("\n" + "=" * 50)