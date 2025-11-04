#!/usr/bin/env python3
"""
Live Feed 测试脚本
用于验证屏幕捕获和OpenCV显示功能是否正常工作
"""

import cv2
import numpy as np
import torch
import torch.nn.functional as F
import time
import gameSelection

def test_live_feed():
    print("🔍 开始测试Live Feed功能...")
    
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
        print(f"   - 游戏窗口: {videoGameWindow}")
        
        print("\n🖼️ 开始捕获和显示测试...")
        print("   - 按 'q' 键退出测试")
        print("   - 按 'space' 键保存当前帧")
        
        frame_count = 0
        start_time = time.time()
        
        while True:
            # 捕获帧
            if camera_type == "bettercam":
                frame = camera.get_latest_frame()
                if frame is not None:
                    npImg = torch.tensor(frame, device='cuda').cpu().numpy()
                else:
                    print("⚠️ bettercam 返回 None")
                    continue
            elif camera_type == "dxcam":
                frame = camera.get_latest_frame()
                if frame is not None:
                    npImg = torch.tensor(frame, device='cuda').cpu().numpy()
                else:
                    print("⚠️ dxcam 返回 None")
                    continue
            else:
                print(f"❌ 未知的相机类型: {camera_type}")
                break
            
            if npImg is None:
                print("⚠️ 捕获的图像为 None")
                continue
                
            # 检查图像数据
            if npImg.size == 0:
                print("⚠️ 捕获的图像为空")
                continue
                
            frame_count += 1
            current_time = time.time()
            fps = frame_count / (current_time - start_time) if (current_time - start_time) > 0 else 0
            
            # 在图像上添加信息
            info_text = [
                f"Frame: {frame_count}",
                f"FPS: {fps:.1f}",
                f"Size: {npImg.shape}",
                f"Type: {camera_type}",
                f"Time: {time.strftime('%H:%M:%S')}"
            ]
            
            # 绘制信息文本
            for i, text in enumerate(info_text):
                y_pos = 30 + i * 25
                cv2.putText(npImg, text, (10, y_pos), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            
            # 在中心画点状准星
            center_x = npImg.shape[1] // 2
            center_y = npImg.shape[0] // 2
            # 绘制点状准星：中心实心圆点 + 外围圆环
            cv2.circle(npImg, (center_x, center_y), 3, (255, 255, 0), -1)  # 实心圆点
            cv2.circle(npImg, (center_x, center_y), 8, (255, 255, 0), 1)   # 外围圆环
            
            # 显示图像
            cv2.imshow('Live Feed Test', npImg)
            
            # 检查按键
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                print("🛑 用户按下 'q' 键，退出测试")
                break
            elif key == ord(' '):
                # 保存当前帧
                filename = f"test_frame_{frame_count}_{int(time.time())}.png"
                cv2.imwrite(filename, npImg)
                print(f"💾 已保存帧: {filename}")
            
            # 每秒打印一次状态
            if frame_count % 30 == 0:
                print(f"📊 状态更新: 帧数={frame_count}, FPS={fps:.1f}, 图像尺寸={npImg.shape}")
        
        # 清理
        camera.stop()
        cv2.destroyAllWindows()
        
        print(f"\n✅ 测试完成!")
        print(f"   - 总帧数: {frame_count}")
        print(f"   - 平均FPS: {fps:.1f}")
        print(f"   - 测试时长: {current_time - start_time:.1f}秒")
        
        return True
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    test_live_feed()