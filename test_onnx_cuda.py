#!/usr/bin/env python3
"""
测试 ONNX Runtime CUDA 提供程序是否可以在没有 CuPy 的情况下工作
"""

import onnxruntime as ort
import numpy as np
import time

def test_onnx_cuda():
    print("=== ONNX Runtime CUDA 测试 ===")
    
    # 检查可用的执行提供程序
    print(f"ONNX Runtime 版本: {ort.__version__}")
    print(f"可用的执行提供程序: {ort.get_available_providers()}")
    
    # 检查 CUDA 提供程序是否可用
    if 'CUDAExecutionProvider' not in ort.get_available_providers():
        print("[ERROR] CUDA 执行提供程序不可用")
        return False
    
    print("✅ CUDA 执行提供程序可用")
    
    # 尝试加载 ONNX 模型
    model_path = 'yolov5s320Half.onnx'
    try:
        print(f"正在加载模型: {model_path}")
        
        # 配置会话选项
        so = ort.SessionOptions()
        so.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
        
        # 创建推理会话，使用 CUDA 提供程序
        ort_sess = ort.InferenceSession(
            model_path, 
            sess_options=so, 
            providers=['CUDAExecutionProvider', 'CPUExecutionProvider']
        )
        
        print("✅ 模型加载成功")
        
        # 获取输入输出信息
        input_name = ort_sess.get_inputs()[0].name
        input_shape = ort_sess.get_inputs()[0].shape
        output_names = [output.name for output in ort_sess.get_outputs()]
        
        print(f"输入名称: {input_name}")
        print(f"输入形状: {input_shape}")
        print(f"输出名称: {output_names}")
        
        # 创建测试输入数据 (使用 float16 因为模型期望这种类型)
        test_input = np.random.randn(1, 3, 320, 320).astype(np.float16)
        print(f"测试输入形状: {test_input.shape}, 数据类型: {test_input.dtype}")
        
        # 进行推理测试
        print("正在进行推理测试...")
        start_time = time.time()
        
        outputs = ort_sess.run(output_names, {input_name: test_input})
        
        inference_time = time.time() - start_time
        print(f"✅ 推理成功! 耗时: {inference_time:.4f} 秒")
        print(f"输出形状: {[output.shape for output in outputs]}")
        
        # 检查当前使用的提供程序
        providers = ort_sess.get_providers()
        print(f"当前使用的提供程序: {providers}")
        
        if 'CUDAExecutionProvider' in providers:
            print("✅ 正在使用 CUDA 执行提供程序")
        else:
            print("[WARNING] 未使用 CUDA 执行提供程序")
    
    return True

except Exception as e:
    print(f"[ERROR] 测试失败: {str(e)}")
    import traceback
    traceback.print_exc()
    return False

if __name__ == "__main__":
    success = test_onnx_cuda()
    if success:
        print("\n[SUCCESS] ONNX Runtime CUDA 测试通过!")
    else:
        print("\n[ERROR] ONNX Runtime CUDA 测试失败!")