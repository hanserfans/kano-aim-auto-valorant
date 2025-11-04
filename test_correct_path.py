#!/usr/bin/env python3
"""
测试正确的 G-Hub 设备路径
"""
import ctypes
import ctypes.wintypes

# Windows API 常量
GENERIC_READ = 0x80000000
GENERIC_WRITE = 0x40000000
FILE_SHARE_READ = 0x00000001
FILE_SHARE_WRITE = 0x00000002
OPEN_EXISTING = 3
INVALID_HANDLE_VALUE = -1

def test_device_path(path):
    """测试设备路径是否可访问"""
    try:
        handle = ctypes.windll.kernel32.CreateFileW(
            path,
            GENERIC_READ | GENERIC_WRITE,
            FILE_SHARE_READ | FILE_SHARE_WRITE,
            None,
            OPEN_EXISTING,
            0,
            None
        )
        
        if handle != INVALID_HANDLE_VALUE:
            print(f"✅ 成功打开: {path}")
            ctypes.windll.kernel32.CloseHandle(handle)
            return True
        else:
            error = ctypes.windll.kernel32.GetLastError()
            print(f"❌ 失败: {path} (错误代码: {error})")
            return False
            
    except Exception as e:
        print(f"❌ 异常: {path} ({e})")
        return False

def main():
    print("=== 测试 G-Hub 设备路径 ===")
    
    # 基于发现的设备 ID ROOT\SYSTEM\0004
    guid = '{1abc05c0-c378-41b9-9cef-df1aba82b015}'
    
    # 测试不同的路径格式
    paths_to_test = [
        f'\\\\?\\ROOT#SYSTEM#0004#{guid}',
        f'\\\\.\\ROOT#SYSTEM#0004#{guid}',
        f'\\\\?\\ROOT\\SYSTEM\\0004\\{guid}',
        f'\\\\.\\ROOT\\SYSTEM\\0004\\{guid}',
        f'\\Device\\ROOT#SYSTEM#0004#{guid}',
        f'\\??\\ROOT#SYSTEM#0004#{guid}',
    ]
    
    print(f"使用 GUID: {guid}")
    print(f"基于发现的设备 ID: ROOT\\SYSTEM\\0004")
    print()
    
    success_count = 0
    for path in paths_to_test:
        if test_device_path(path):
            success_count += 1
    
    print(f"\n总结: {success_count}/{len(paths_to_test)} 个路径成功")
    
    if success_count == 0:
        print("\n⚠️  所有路径都失败了。可能的原因:")
        print("1. G-Hub 虚拟总线枚举器状态为 Error")
        print("2. 需要重启 G-Hub 或重新安装")
        print("3. 设备驱动程序问题")
        print("4. 权限不足")

if __name__ == "__main__":
    main()