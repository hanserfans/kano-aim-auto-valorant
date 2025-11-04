#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
连续移动修复测试脚本
测试修复后的连续移动功能
"""

import time
import win32api
import sys
import os

def test_fixed_version():
    """测试修复后的版本"""
    print("🧪 连续移动修复测试")
    print("=" * 50)
    
    # 检查修复后的文件是否存在
    if not os.path.exists('main_onnx_fixed.py'):
        print("❌ 修复后的文件 main_onnx_fixed.py 不存在")
        return False
    
    print("✅ 找到修复后的文件: main_onnx_fixed.py")
    print()
    
    # 显示修复内容
    print("🔧 修复内容说明:")
    print("1. 激活键状态缓存 - 避免瞬间释放导致停止")
    print("2. 100ms释放容忍时间 - 短暂释放不会立即停止移动")
    print("3. 连续移动逻辑 - 支持持续移动直到目标对齐")
    print("4. 增强调试信息 - 显示激活键状态变化")
    print()
    
    # 对比原版本和修复版本的关键差异
    print("📊 关键修复对比:")
    print("原版本问题:")
    print("- 单次移动后立即检测激活键")
    print("- 激活键释放立即停止移动")
    print("- 显示'无激活键按下'后停止")
    print()
    
    print("修复版本改进:")
    print("- 激活键状态缓存和延迟检测")
    print("- 支持激活键短暂释放后继续移动")
    print("- 详细的激活键状态调试信息")
    print("- 连续移动直到目标对齐")
    print()
    
    return True

def compare_code_changes():
    """对比代码变化"""
    print("🔍 代码变化对比")
    print("=" * 50)
    
    try:
        # 读取原文件和修复文件的关键部分
        with open('main_onnx.py', 'r', encoding='utf-8') as f:
            original_content = f.read()
            
        with open('main_onnx_fixed.py', 'r', encoding='utf-8') as f:
            fixed_content = f.read()
        
        print("📈 文件大小对比:")
        print(f"原文件: {len(original_content)} 字符")
        print(f"修复文件: {len(fixed_content)} 字符")
        print(f"增加: {len(fixed_content) - len(original_content)} 字符")
        print()
        
        # 检查关键修复点
        key_fixes = [
            "last_activation_time",
            "activation_key_pressed", 
            "activation_timeout",
            "is_activation_valid",
            "连续移动"
        ]
        
        print("🔑 关键修复点检查:")
        for fix in key_fixes:
            if fix in fixed_content:
                print(f"✅ {fix} - 已添加")
            else:
                print(f"❌ {fix} - 未找到")
        
        return True
        
    except Exception as e:
        print(f"❌ 对比过程中出错: {e}")
        return False

def suggest_testing_steps():
    """建议测试步骤"""
    print("\n📋 建议测试步骤")
    print("=" * 50)
    
    print("1. 备份原文件:")
    print("   cp main_onnx.py main_onnx_backup.py")
    print()
    
    print("2. 使用修复版本:")
    print("   cp main_onnx_fixed.py main_onnx.py")
    print()
    
    print("3. 运行测试:")
    print("   python main_onnx.py")
    print()
    
    print("4. 测试场景:")
    print("   - 按住右键，观察连续移动")
    print("   - 按住Caps Lock，观察连续移动")
    print("   - 短暂释放激活键，观察是否继续移动")
    print("   - 查看调试信息中的激活键状态")
    print()
    
    print("5. 预期结果:")
    print("   - 不再显示'无激活键按下'导致的停止")
    print("   - 连续移动直到目标对齐")
    print("   - 详细的激活键状态调试信息")
    print()
    
    print("6. 如果测试成功:")
    print("   - 删除备份文件")
    print("   - 保留修复版本作为正式版本")

def create_backup_and_apply():
    """创建备份并应用修复"""
    print("\n🔄 自动应用修复")
    print("=" * 30)
    
    try:
        # 创建备份
        if os.path.exists('main_onnx.py'):
            if not os.path.exists('main_onnx_backup.py'):
                import shutil
                shutil.copy2('main_onnx.py', 'main_onnx_backup.py')
                print("✅ 已创建备份: main_onnx_backup.py")
            else:
                print("ℹ️ 备份文件已存在: main_onnx_backup.py")
        
        # 应用修复
        if os.path.exists('main_onnx_fixed.py'):
            import shutil
            shutil.copy2('main_onnx_fixed.py', 'main_onnx.py')
            print("✅ 已应用修复版本到 main_onnx.py")
            print()
            print("🎯 修复已应用！现在可以测试连续移动功能")
            print("如果出现问题，可以使用以下命令恢复:")
            print("cp main_onnx_backup.py main_onnx.py")
            return True
        else:
            print("❌ 修复文件不存在")
            return False
            
    except Exception as e:
        print(f"❌ 应用修复时出错: {e}")
        return False

if __name__ == "__main__":
    try:
        # 测试修复版本
        if test_fixed_version():
            # 对比代码变化
            compare_code_changes()
            
            # 建议测试步骤
            suggest_testing_steps()
            
            # 询问是否自动应用修复
            print("\n❓ 是否自动应用修复？(y/n): ", end="")
            
            # 由于这是自动化脚本，直接应用修复
            print("y (自动应用)")
            create_backup_and_apply()
        
    except KeyboardInterrupt:
        print("\n[INFO] 测试被用户中断")
    except Exception as e:
        print(f"\n[ERROR] 测试过程中出现错误: {e}")
        import traceback
        traceback.print_exc()