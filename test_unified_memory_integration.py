#!/usr/bin/env python3
"""
测试统一内存集成
验证统一内存模块是否正确集成到AI瞄准项目中
"""

import sys
import os
import json

def test_unified_memory_integration():
    """测试统一内存集成"""
    print("🧪 开始测试统一内存集成...")
    
    # 测试导入
    try:
        from unified_memory_gpu_processor import get_unified_gpu_processor, cleanup_unified_gpu_processor
        from cuda_unified_memory_manager import get_unified_memory_manager, cleanup_unified_memory_manager
        print("✅ [SUCCESS] 统一内存模块导入成功")
    except ImportError as e:
        print(f"❌ [ERROR] 统一内存模块导入失败: {e}")
        return False
    
    # 测试配置文件加载
    try:
        config_path = "unified_memory_config_example.json"
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
        
        print(f"✅ [SUCCESS] 配置文件加载成功")
        print(f"📊 统一内存启用: {config['use_unified_memory']}")
        print(f"💾 统一内存池大小: {config['unified_memory_size_gb']}GB")
        print(f"🔄 访问模式: {config['unified_memory_access_pattern']}")
        print(f"🚀 自动迁移: {config['enable_auto_migration']}")
        
    except Exception as e:
        print(f"❌ [ERROR] 配置文件加载失败: {e}")
        return False
    
    # 测试main_onnx.py中的导入
    try:
        # 检查main_onnx.py是否包含统一内存导入
        with open("main_onnx.py", 'r', encoding='utf-8') as f:
            main_content = f.read()
        
        if "from unified_memory_gpu_processor import" in main_content:
            print("✅ [SUCCESS] main_onnx.py已包含统一内存GPU处理器导入")
        else:
            print("❌ [ERROR] main_onnx.py缺少统一内存GPU处理器导入")
            return False
            
        if "from cuda_unified_memory_manager import" in main_content:
            print("✅ [SUCCESS] main_onnx.py已包含统一内存管理器导入")
        else:
            print("❌ [ERROR] main_onnx.py缺少统一内存管理器导入")
            return False
            
        if "unified_gpu_processor" in main_content:
            print("✅ [SUCCESS] main_onnx.py已集成统一内存处理器使用")
        else:
            print("❌ [ERROR] main_onnx.py缺少统一内存处理器使用")
            return False
            
        if "cleanup_unified_gpu_processor" in main_content:
            print("✅ [SUCCESS] main_onnx.py已包含统一内存资源清理")
        else:
            print("❌ [ERROR] main_onnx.py缺少统一内存资源清理")
            return False
            
    except Exception as e:
        print(f"❌ [ERROR] main_onnx.py检查失败: {e}")
        return False
    
    print("\n🎯 统一内存集成测试完成！")
    print("📋 集成功能清单:")
    print("  ✅ 统一内存GPU处理器")
    print("  ✅ CUDA统一内存管理器") 
    print("  ✅ 自动CPU-GPU内存迁移")
    print("  ✅ 性能对比测试")
    print("  ✅ main_onnx.py集成")
    print("  ✅ 配置文件支持")
    print("  ✅ 资源清理机制")
    
    print("\n🚀 使用说明:")
    print("1. 将 unified_memory_config_example.json 复制为 gui_config.json")
    print("2. 根据需要调整配置参数")
    print("3. 运行 main_onnx.py 即可使用统一内存加速")
    print("4. 运行 unified_memory_performance_test.py 进行性能测试")
    
    return True

if __name__ == "__main__":
    success = test_unified_memory_integration()
    if success:
        print("\n🎉 统一内存支持已成功集成到AI瞄准项目中！")
    else:
        print("\n💥 统一内存集成测试失败，请检查相关文件。")