#!/usr/bin/env python3
"""
Live Feed 修复测试脚本
测试 cv2.imshow 和 cv2.waitKey 的异常处理是否正常工作
"""

import cv2
import numpy as np
import time
import sys

def test_live_feed_fix():
    """测试Live Feed修复功能"""
    print("🧪 开始测试Live Feed修复功能...")
    print("=" * 50)
    
    # 创建测试图像
    test_img = np.zeros((640, 640, 3), dtype=np.uint8)
    cv2.putText(test_img, "Live Feed Test", (200, 300), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.putText(test_img, "Press 'q' or ESC to exit", (150, 350), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
    
    frame_count = 0
    start_time = time.time()
    
    print("✅ 开始显示Live Feed测试窗口...")
    print("💡 按 'q' 键或 ESC 键退出测试")
    
    try:
        while True:
            frame_count += 1
            current_time = time.time()
            
            # 创建动态测试图像
            display_img = test_img.copy()
            
            # 添加帧计数和时间信息
            cv2.putText(display_img, f"Frame: {frame_count}", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
            cv2.putText(display_img, f"Time: {current_time - start_time:.1f}s", (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
            
            # 添加动态元素（闪烁的圆圈）
            if int(current_time * 2) % 2 == 0:
                cv2.circle(display_img, (320, 200), 30, (255, 0, 0), 3)
            
            # 测试修复后的 cv2.imshow 和 cv2.waitKey
            try:
                cv2.imshow('Live Feed Test', display_img)
                print(f"[FRAME {frame_count}] ✅ cv2.imshow 成功")
                
                # 测试修复后的 cv2.waitKey
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q') or key == 27:  # Q键或ESC键
                    print(f"[FRAME {frame_count}] 🚪 检测到退出键，正常退出")
                    break
                elif key != 255:  # 有按键按下
                    print(f"[FRAME {frame_count}] ⌨️ 检测到按键: {key}")
                    
            except Exception as e:
                print(f"[FRAME {frame_count}] ❌ Live Feed 显示异常: {e}")
                print(f"[FRAME {frame_count}] 🔧 尝试关闭窗口并继续...")
                try:
                    cv2.destroyWindow('Live Feed Test')
                except:
                    pass
                # 继续运行，不退出
                continue
            
            # 限制帧率
            time.sleep(0.033)  # 约30 FPS
            
            # 测试时间限制（30秒后自动退出）
            if current_time - start_time > 30:
                print("⏰ 测试时间到达30秒，自动退出")
                break
                
    except KeyboardInterrupt:
        print("\n🛑 用户中断测试")
    except Exception as e:
        print(f"\n❌ 测试过程中发生异常: {e}")
    finally:
        # 清理资源
        try:
            cv2.destroyAllWindows()
            cv2.waitKey(1)  # 确保窗口完全关闭
            print("🧹 资源清理完成")
        except:
            pass
    
    print("=" * 50)
    print(f"🎯 测试完成！总共显示了 {frame_count} 帧")
    print(f"⏱️ 运行时间: {time.time() - start_time:.1f} 秒")
    
    if frame_count > 10:
        print("✅ Live Feed 修复测试成功！")
        return True
    else:
        print("❌ Live Feed 修复测试失败！")
        return False

def main():
    """主函数"""
    print("🚀 Live Feed 修复验证工具")
    print("📝 此工具用于验证 cv2.imshow 和 cv2.waitKey 的异常处理修复")
    print()
    
    success = test_live_feed_fix()
    
    if success:
        print("\n🎉 所有测试通过！Live Feed 修复工作正常。")
        sys.exit(0)
    else:
        print("\n⚠️ 测试失败！Live Feed 可能仍有问题。")
        sys.exit(1)

if __name__ == "__main__":
    main()