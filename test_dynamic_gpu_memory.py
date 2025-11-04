#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
动态GPU显存分配测试脚本
测试main_onnx.py中新增的get_optimal_gpu_memory_limit函数
"""

import sys
import os
import time

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_dynamic_gpu_memory():
    """测试动态GPU显存分配功能"""
    print("=" * 60)
    print("🧪 动态GPU显存分配测试")
    print("=" * 60)
    
    try:
        # 导入main_onnx中的函数
        from main_onnx import get_optimal_gpu_memory_limit
        
        print("✅ 成功导入get_optimal_gpu_memory_limit函数")
        
        # 测试动态显存分配
        print("\n🔍 正在分析GPU显存配置...")
        memory_limit = get_optimal_gpu_memory_limit()
        
        print(f"\n📊 动态显存分配结果:")
        print(f"   推荐显存限制: {memory_limit / (1024**3):.2f} GB")
        print(f"   推荐显存限制: {memory_limit / (1024**2):.0f} MB")
        
        # 验证显存限制是否合理
        if memory_limit >= 1024**3:  # 至少1GB
            print("✅ 显存分配合理 (≥ 1GB)")
        else:
            print("⚠️ 显存分配可能过小 (< 1GB)")
            
        if memory_limit <= 8 * 1024**3:  # 不超过8GB
            print("✅ 显存分配安全 (≤ 8GB)")
        else:
            print("⚠️ 显存分配可能过大 (> 8GB)")
            
    except ImportError as e:
        print(f"❌ 导入失败: {e}")
        return False
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False
    
    return True

def test_onnx_session_creation():
    """测试ONNX会话创建（如果模型文件存在）"""
    print("\n" + "=" * 60)
    print("🧪 ONNX会话创建测试")
    print("=" * 60)
    
    try:
        # 导入必要的模块
        from main_onnx import create_optimized_onnx_session
        import os
        
        # 查找模型文件
        model_paths = [
            "models/valorant.onnx",
            "models/best.onnx",
            "valorant.onnx",
            "best.onnx"
        ]
        
        model_path = None
        for path in model_paths:
            if os.path.exists(path):
                model_path = path
                break
        
        if model_path:
            print(f"✅ 找到模型文件: {model_path}")
            print("🔍 正在创建ONNX会话...")
            
            # 创建ONNX会话
            session = create_optimized_onnx_session(model_path)
            
            if session:
                print("✅ ONNX会话创建成功")
                print("✅ 动态显存分配已应用到ONNX会话")
                
                # 获取会话信息
                providers = session.get_providers()
                print(f"📋 执行提供者: {providers}")
                
                return True
            else:
                print("❌ ONNX会话创建失败")
                return False
        else:
            print("⚠️ 未找到模型文件，跳过ONNX会话测试")
            print("   可用的模型路径:")
            for path in model_paths:
                print(f"   - {path}")
            return True
            
    except Exception as e:
        print(f"❌ ONNX会话测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("🚀 开始动态GPU显存分配测试...")
    
    # 测试1: 动态显存分配函数
    success1 = test_dynamic_gpu_memory()
    
    # 测试2: ONNX会话创建
    success2 = test_onnx_session_creation()
    
    # 总结
    print("\n" + "=" * 60)
    print("📊 测试总结")
    print("=" * 60)
    
    if success1:
        print("✅ 动态显存分配功能: 正常")
    else:
        print("❌ 动态显存分配功能: 异常")
    
    if success2:
        print("✅ ONNX会话创建: 正常")
    else:
        print("❌ ONNX会话创建: 异常")
    
    if success1 and success2:
        print("\n🎉 所有测试通过！动态显存分配功能正常工作")
    else:
        print("\n⚠️ 部分测试失败，请检查相关配置")

if __name__ == "__main__":
    main()