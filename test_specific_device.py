#!/usr/bin/env python3
"""
专门测试 ROOT\SYSTEM\0004 设备路径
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

def test_device_path_detailed(path):
    """详细测试设备路径"""
    print(f"\n测试路径: {path}")
    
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
            print(f"✅ 成功打开设备!")
            ctypes.windll.kernel32.CloseHandle(handle)
            return True
        else:
            error = ctypes.windll.kernel32.GetLastError()
            error_messages = {
                2: "文件未找到 (ERROR_FILE_NOT_FOUND)",
                3: "路径未找到 (ERROR_PATH_NOT_FOUND)", 
                5: "访问被拒绝 (ERROR_ACCESS_DENIED)",
                32: "共享冲突 (ERROR_SHARING_VIOLATION)",
                87: "参数错误 (ERROR_INVALID_PARAMETER)",
                123: "文件名语法错误 (ERROR_INVALID_NAME)",
                1314: "客户端没有所需的特权 (ERROR_PRIVILEGE_NOT_HELD)"
            }
            error_msg = error_messages.get(error, f"未知错误 ({error})")
            print(f"❌ 失败: {error_msg}")
            return False
            
    except Exception as e:
        print(f"❌ 异常: {e}")
        return False

def main():
    print("=== 专门测试 ROOT\\SYSTEM\\0004 设备 ===")
    
    # 基于诊断发现的确切设备
    device_id = "0004"
    guid = '{1abc05c0-c378-41b9-9cef-df1aba82b015}'
    
    # 测试各种可能的路径格式
    test_paths = [
        # 标准格式
        f'\\\\?\\ROOT#SYSTEM#{device_id}#{guid}',
        f'\\\\.\\ROOT#SYSTEM#{device_id}#{guid}',
        
        # 带前缀零的格式
        f'\\\\?\\ROOT#SYSTEM#000{device_id}#{guid}',
        f'\\\\.\\ROOT#SYSTEM#000{device_id}#{guid}',
        
        # 不同的分隔符
        f'\\\\?\\ROOT\\SYSTEM\\{device_id}\\{guid}',
        f'\\\\.\\ROOT\\SYSTEM\\{device_id}\\{guid}',
        
        # 设备接口格式
        f'\\\\?\\ROOT#SYSTEM#{device_id}#{{1abc05c0-c378-41b9-9cef-df1aba82b015}}',
        f'\\\\.\\ROOT#SYSTEM#{device_id}#{{1abc05c0-c378-41b9-9cef-df1aba82b015}}',
        
        # 尝试不同的设备前缀
        f'\\Device\\ROOT#SYSTEM#{device_id}#{guid}',
        f'\\??\\ROOT#SYSTEM#{device_id}#{guid}',
    ]
    
    print(f"设备 ID: {device_id}")
    print(f"GUID: {guid}")
    
    success_count = 0
    for path in test_paths:
        if test_device_path_detailed(path):
            success_count += 1
            print(f"🎉 找到工作路径: {path}")
            break  # 找到第一个工作的路径就停止
    
    print(f"\n总结: {success_count}/{len(test_paths)} 个路径成功")
    
    if success_count == 0:
        print("\n❌ 所有路径都失败了")
        print("\n可能的原因:")
        print("1. G-Hub 虚拟设备接口未正确初始化")
        print("2. 设备驱动程序问题")
        print("3. 需要特殊的设备接口访问方式")
        print("4. G-Hub 版本兼容性问题")
        
        print("\n建议的解决步骤:")
        print("1. 在设备管理器中检查 'Logitech G HUB Virtual Bus Enumerator' 的状态")
        print("2. 尝试禁用并重新启用该设备")
        print("3. 重新安装 G-Hub 软件")
        print("4. 检查是否有 G-Hub 更新")

if __name__ == "__main__":
    main()