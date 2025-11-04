#!/usr/bin/env python3
"""
Test script to verify GUID fix for G-Hub device initialization
验证G-Hub设备初始化GUID修复的测试脚本
"""

import sys
import os
import ctypes
from ctypes import windll

def is_admin():
    """Check if running with administrator privileges"""
    try:
        return windll.shell32.IsUserAnAdmin()
    except:
        return False

def test_device_paths():
    """Test different device paths to find working one"""
    print("=== Testing Device Path Access ===")
    print(f"Administrator privileges: {'Yes' if is_admin() else 'No'}")
    
    # Test both GUIDs
    guids = [
        '{1abc05c0-c378-41b9-9cef-df1aba82b015}',  # Original g-input GUID
        '{1bc4b5a5-8d52-4136-9f9b-2c7cd1a1e6e6}'   # Previous GUID we used
    ]
    
    for guid_idx, guid in enumerate(guids):
        print(f"\n--- Testing GUID {guid_idx + 1}: {guid} ---")
        
        for i in range(1, 10):
            device_path = f'\\??\\ROOT#SYSTEM#000{i}#{guid}'
            print(f"Testing device path: {device_path}")
            
            try:
                # Try to open the device
                handle = windll.kernel32.CreateFileW(
                    device_path,
                    0xC0000000,  # GENERIC_READ | GENERIC_WRITE
                    0,           # FILE_SHARE_NONE
                    None,        # lpSecurityAttributes
                    3,           # OPEN_EXISTING
                    0,           # FILE_ATTRIBUTE_NORMAL
                    None         # hTemplateFile
                )
                
                if handle != -1:  # INVALID_HANDLE_VALUE
                    print(f"✅ Successfully opened device: {device_path}")
                    windll.kernel32.CloseHandle(handle)
                    return device_path
                else:
                    error_code = windll.kernel32.GetLastError()
                    print(f"❌ Failed to open device: {device_path} (Error: {error_code})")
                    
            except Exception as e:
                print(f"❌ Exception opening device: {device_path} - {e}")
    
    print("\n❌ No working device path found")
    return None

def main():
    print("G-Hub Device Path Test")
    print("=" * 50)
    
    if not is_admin():
        print("⚠️  Warning: Not running as administrator")
        print("Some device access may fail without admin privileges")
    
    working_path = test_device_paths()
    
    if working_path:
        print(f"\n✅ Found working device path: {working_path}")
    else:
        print("\n❌ No working device paths found")
        print("\nTroubleshooting:")
        print("1. Ensure G-Hub is running")
        print("2. Check if Logitech device is connected")
        print("3. Try running as administrator")
    
    print("\nPress Enter to exit...")
    input()

if __name__ == "__main__":
    main()