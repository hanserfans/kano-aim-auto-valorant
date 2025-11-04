#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
音频提示测试脚本
测试winsound.Beep功能是否正常工作
"""

import winsound
import time

def test_audio_beep():
    """测试音频提示功能"""
    print("🎵 开始测试音频提示功能...")
    print("即将播放3次提示音，每次间隔1秒")
    
    for i in range(3):
        try:
            print(f"🔊 播放第 {i+1} 次提示音...")
            winsound.Beep(800, 100)  # 频率800Hz，持续100毫秒
            print("✅ 提示音播放成功")
            time.sleep(1)
        except Exception as e:
            print(f"❌ 提示音播放失败: {e}")
            return False
    
    print("🎯 音频提示功能测试完成！")
    return True

if __name__ == "__main__":
    test_audio_beep()
    input("按回车键退出...")