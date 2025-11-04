#!/usr/bin/env python3
"""
Screenshot Optimizer 测试脚本
用于验证screenshot_optimizer是否正常工作
"""

import cv2
import numpy as np
import torch
import torch.nn.functional as F
import time
import gameSelection
from screenshot_optimizer import get_screenshot_optimizer

def test_screenshot_optimizer():
    print("🔍 开始测试Screenshot Optimizer...")
    
    try:
        # 使用gameSelection获取相机
        print("📷 初始化屏幕捕获...")
        result = gameSelection.gameSelection()
        if result is None:
            print("❌ 游戏选择失败")
            return False
            
        camera, cWidth, cHeight, camera_type, videoGameWindow = result
        print(f"✅ 屏幕捕获初始化成功")
        print(f"   - 相机类型: {camera_type}")
        print(f"   - 捕获尺寸: {cWidth}x{cHeight}")
        
        # 初始化screenshot_optimizer
        print("🚀 初始化Screenshot Optimizer...")
        screenshot_optimizer = get_screenshot_optimizer(camera, camera_type)
        screenshot_optimizer.enable_async_capture()
        print("✅ Screenshot Optimizer初始化成功")
        
        print("\n🖼️ 开始捕获和显示测试...")
        print("   - 按 'q' 键退出测试")
        print("   - 按 'space' 键保存当前帧")
        print("   - 按 '1' 键测试直接捕获")
        print("   - 按 '2' 键测试优化捕获")
        
        frame_count = 0
        start_time = time.time()
        test_mode = "optimizer"  # "direct" 或 "optimizer"
        
        while True:
            # 根据测试模式获取帧
            if test_mode == "direct":
                # 直接从相机获取
                if camera_type == "bettercam":
                    frame = camera.get_latest_frame()
                    if frame is not None:
                        npImg = torch.tensor(frame, device='cuda').cpu().numpy()
                    else:
                        npImg = None
                elif camera_type == "dxcam":
                    frame = camera.get_latest_frame()
                    if frame is not None:
                        npImg = torch.tensor(frame, device='cuda').cpu().numpy()
                    else:
                        npImg = None
                else:
                    npImg = None
            else:
                # 使用screenshot_optimizer获取
                npImg = screenshot_optimizer.get_optimized_frame(use_cache=True)
            
            if npImg is not None:
                # 检查图像是否为空或全黑
                if npImg.size == 0:
                    print("⚠️ 捕获的图像为空")
                    continue
                    
                # 检查是否为全黑图像
                mean_value = np.mean(npImg)
                if mean_value < 5:  # 几乎全黑
                    print(f"⚠️ 捕获的图像几乎全黑 (平均值: {mean_value:.2f}) - 模式: {test_mode}")
                else:
                    if frame_count % 30 == 0:  # 每30帧打印一次
                        print(f"✅ 捕获正常 (平均值: {mean_value:.2f}) - 模式: {test_mode}")
                
                # 转换颜色格式用于显示
                if len(npImg.shape) == 3 and npImg.shape[2] == 4:  # BGRA
                    npImg = cv2.cvtColor(npImg, cv2.COLOR_BGRA2BGR)
                
                # 在图像上添加信息
                cv2.putText(npImg, f"Mode: {test_mode}", (10, 30), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                cv2.putText(npImg, f"Frame: {frame_count}", (10, 60), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                cv2.putText(npImg, f"Mean: {mean_value:.1f}", (10, 90), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                cv2.putText(npImg, f"Size: {npImg.shape[1]}x{npImg.shape[0]}", (10, 120), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                
                # 显示图像
                cv2.imshow('Screenshot Optimizer Test', npImg)
                
                frame_count += 1
                
                # 每秒显示一次统计
                current_time = time.time()
                if current_time - start_time >= 1.0:
                    fps = frame_count / (current_time - start_time)
                    print(f"📊 FPS: {fps:.1f}, 帧数: {frame_count}, 平均值: {mean_value:.2f}, 模式: {test_mode}")
                    start_time = current_time
                    frame_count = 0
                    
            else:
                print(f"❌ 获取帧失败 - 模式: {test_mode}")
                time.sleep(0.1)
                continue
            
            # 检查按键
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                print("🛑 用户退出测试")
                break
            elif key == ord(' '):
                # 保存当前帧
                filename = f"optimizer_test_{test_mode}_{int(time.time())}.png"
                cv2.imwrite(filename, npImg)
                print(f"💾 已保存帧: {filename}")
            elif key == ord('1'):
                test_mode = "direct"
                print("🔄 切换到直接捕获模式")
                frame_count = 0
                start_time = time.time()
            elif key == ord('2'):
                test_mode = "optimizer"
                print("🔄 切换到优化器捕获模式")
                frame_count = 0
                start_time = time.time()
        
        # 清理
        screenshot_optimizer.disable_async_capture()
        screenshot_optimizer.cleanup()
        cv2.destroyAllWindows()
        print("✅ 测试完成")
        return True
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    test_screenshot_optimizer()