"""
Test script to verify installation and dependencies
"""

def test_imports():
    """Test if all required modules can be imported"""
    print("Testing imports...")
    
    try:
        import cv2
        print("✓ OpenCV imported successfully")
    except ImportError as e:
        print(f"✗ OpenCV import failed: {e}")
        return False
    
    try:
        import mediapipe as mp
        print("✓ MediaPipe imported successfully")
    except ImportError as e:
        print(f"✗ MediaPipe import failed: {e}")
        return False
    
    try:
        import pyautogui
        print("✓ PyAutoGUI imported successfully")
    except ImportError as e:
        print(f"✗ PyAutoGUI import failed: {e}")
        return False
    
    try:
        import numpy as np
        print("✓ NumPy imported successfully")
    except ImportError as e:
        print(f"✗ NumPy import failed: {e}")
        return False
    
    return True

def test_project_modules():
    """Test if project modules can be imported"""
    print("\nTesting project modules...")
    
    try:
        import config
        print("✓ Config module imported successfully")
    except ImportError as e:
        print(f"✗ Config module import failed: {e}")
        return False
    
    try:
        from hand_tracker import HandTracker
        print("✓ HandTracker module imported successfully")
    except ImportError as e:
        print(f"✗ HandTracker module import failed: {e}")
        return False
    
    try:
        from gesture_detector import GestureDetector
        print("✓ GestureDetector module imported successfully")
    except ImportError as e:
        print(f"✗ GestureDetector module import failed: {e}")
        return False
    
    try:
        from mouse_controller import MouseController
        print("✓ MouseController module imported successfully")
    except ImportError as e:
        print(f"✗ MouseController module import failed: {e}")
        return False
    
    return True

def test_camera():
    """Test if camera can be accessed"""
    print("\nTesting camera access...")
    
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            print("✓ Camera accessed successfully")
            cap.release()
            return True
        else:
            print("✗ Camera access failed")
            return False
    except Exception as e:
        print(f"✗ Camera test failed: {e}")
        return False

def test_screen_info():
    """Test if screen information can be obtained"""
    print("\nTesting screen information...")
    
    try:
        import pyautogui
        width, height = pyautogui.size()
        print(f"✓ Screen size detected: {width}x{height}")
        return True
    except Exception as e:
        print(f"✗ Screen info test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("Virtual Hand Gesture Mouse - Installation Test")
    print("=" * 50)
    
    all_tests_passed = True
    
    # Test imports
    if not test_imports():
        all_tests_passed = False
    
    # Test project modules
    if not test_project_modules():
        all_tests_passed = False
    
    # Test camera
    if not test_camera():
        all_tests_passed = False
    
    # Test screen info
    if not test_screen_info():
        all_tests_passed = False
    
    print("\n" + "=" * 50)
    if all_tests_passed:
        print("✓ All tests passed! Installation is successful.")
        print("You can now run: python hand_gesture_mouse.py")
    else:
        print("✗ Some tests failed. Please check the installation.")
        print("Try running: pip install -r requirements.txt")

if __name__ == "__main__":
    main()
