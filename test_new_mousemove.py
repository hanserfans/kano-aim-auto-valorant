"""
Test script for the new simplified MouseMove module
测试新的简化MouseMove模块
"""

import sys
import os
import time
import win32api

# Add mouse_driver to path
mouse_driver_path = os.path.join(os.path.dirname(__file__), 'mouse_driver')
sys.path.insert(0, mouse_driver_path)

def check_admin():
    """Check if running with administrator privileges"""
    try:
        import ctypes
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def enabled():
    """Check if right mouse button is pressed"""
    return win32api.GetKeyState(0x02) in (-127, -128)

def main():
    print("=== Testing New MouseMove Module ===")
    print(f"Administrator privileges: {'Yes' if check_admin() else 'No'}")
    
    try:
        # Import the new MouseMove module
        from MouseMove import MouseMove, initialize_mouse, move_mouse
        
        print("MouseMove module imported successfully")
        
        # Initialize mouse
        print("Initializing mouse...")
        success = initialize_mouse()
        
        if success:
            print("✅ Mouse initialized successfully!")
            print("Hold right mouse button to test movement...")
            print("Press Ctrl+C to exit")
            
            x, y = 1, 1  # Small movement values
            
            while True:
                if enabled():
                    result = move_mouse(x, y)
                    if result:
                        print(f"Mouse moved: ({x}, {y})")
                    else:
                        print("Mouse move failed")
                    time.sleep(0.01)  # Small delay
                else:
                    time.sleep(0.1)  # Longer delay when not moving
                    
        else:
            print("❌ Failed to initialize mouse")
            print("Troubleshooting:")
            print("1. Run as administrator")
            print("2. Ensure G-Hub is running")
            print("3. Check if Logitech device is connected")
            
    except ImportError as e:
        print(f"❌ Failed to import MouseMove: {e}")
    except KeyboardInterrupt:
        print("\nTest stopped by user")
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        try:
            from MouseMove import close_mouse
            close_mouse()
            print("Mouse connection closed")
        except:
            pass

if __name__ == "__main__":
    main()