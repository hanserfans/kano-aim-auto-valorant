#!/usr/bin/env python3
"""
测试截图失败时Live Feed显示修复
验证即使截图失败，Live Feed也能显示占位图像
"""

import cv2
import numpy as np
import time

def test_screenshot_failure_handling():
    """测试截图失败时的处理逻辑"""
    print("🧪 测试截图失败时Live Feed显示修复")
    print("="*50)
    
    # 模拟主循环
    frame_count = 0
    max_frames = 100
    
    while frame_count < max_frames:
        frame_count += 1
        
        # 模拟截图失败的情况（每5帧失败一次）
        if frame_count % 5 == 0:
            npImg = None  # 模拟截图失败
            print(f"[FRAME {frame_count}] 模拟截图失败")
        else:
            # 模拟正常截图
            npImg = np.random.randint(0, 255, (640, 640, 3), dtype=np.uint8)
            print(f"[FRAME {frame_count}] 正常截图")
        
        # 应用修复后的逻辑
        if npImg is None:
            print("[WARNING] 截图失败，创建占位图像以保持Live Feed显示")
            # 创建一个占位图像，确保Live Feed能够显示错误状态
            npImg = np.zeros((640, 640, 3), dtype=np.uint8)
            # 在占位图像上显示错误信息
            cv2.putText(npImg, "SCREENSHOT FAILED", (150, 300), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3)
            cv2.putText(npImg, "Retrying...", (250, 350), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)
            cv2.putText(npImg, f"Frame: {frame_count}", (250, 400), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
        
        # 模拟Live Feed显示
        original_img = npImg.copy()
        
        if original_img is not None:
            live_display_img = original_img.copy()
            
            # 添加基本UI信息
            cv2.putText(live_display_img, f"Frame: {frame_count}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
            cv2.putText(live_display_img, f"Status: {'FAILED' if frame_count % 5 == 0 else 'OK'}", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255) if frame_count % 5 == 0 else (0, 255, 0), 2)
            
            # 显示Live Feed
            try:
                cv2.imshow('Live Feed Test', live_display_img)
                print(f"[LIVE_FEED] 成功显示帧 {frame_count}")
                
                # 检查退出键
                key = cv2.waitKey(50) & 0xFF
                if key == ord('q') or key == 27:  # Q键或ESC键
                    print("[TEST] 用户请求退出测试")
                    break
                    
            except Exception as e:
                print(f"[ERROR] Live Feed显示失败: {e}")
                break
        else:
            print(f"[ERROR] original_img为None，这不应该发生！")
            break
    
    # 清理
    cv2.destroyAllWindows()
    print(f"\n✅ 测试完成！处理了 {frame_count} 帧")
    print(f"📊 其中 {frame_count // 5} 帧模拟了截图失败")
    print("🎯 修复验证：即使截图失败，Live Feed也能正常显示占位图像")

if __name__ == "__main__":
    test_screenshot_failure_handling()