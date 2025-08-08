"""
Configuration settings for Virtual Hand Gesture Mouse
"""

# Camera settings
CAMERA_WIDTH = 640
CAMERA_HEIGHT = 480
CAMERA_FPS = 30

# Hand detection settings
HAND_DETECTION_CONFIDENCE = 0.7
HAND_TRACKING_CONFIDENCE = 0.5
MAX_NUM_HANDS = 1

# Mouse control settings
MOVEMENT_SMOOTHING = 0.5  # Smoothing factor for cursor movement (0-1)
MOVEMENT_SENSITIVITY = 1.5  # Sensitivity multiplier for cursor movement
DEAD_ZONE = 0.1  # Minimum movement threshold (0-1)

# Gesture detection settings
PINCH_THRESHOLD = 0.05  # Distance threshold for pinch detection
GESTURE_COOLDOWN = 0.3  # Seconds between gesture detections
SCROLL_SENSITIVITY = 2.0  # Sensitivity for scroll gestures

# Screen mapping
SCREEN_MARGIN = 50  # Pixels from screen edge for mapping
CALIBRATION_FRAMES = 30  # Frames to collect for calibration

# Visual feedback settings
DRAW_HAND_LANDMARKS = True
DRAW_GESTURE_INFO = True
DRAW_CURSOR_POSITION = True

# Colors (BGR format)
COLORS = {
    'hand_landmarks': (0, 255, 0),      # Green
    'index_finger': (255, 0, 0),        # Blue
    'pinch_detected': (0, 0, 255),      # Red
    'gesture_text': (255, 255, 255),    # White
    'cursor_position': (0, 255, 255),   # Yellow
}

# Gesture types
GESTURES = {
    'LEFT_CLICK': 'left_click',
    'RIGHT_CLICK': 'right_click', 
    'DOUBLE_CLICK': 'double_click',
    'SCROLL_UP': 'scroll_up',
    'SCROLL_DOWN': 'scroll_down',
    'NO_GESTURE': 'no_gesture'
}

# Finger indices (MediaPipe hand landmarks)
FINGER_INDICES = {
    'thumb_tip': 4,
    'index_tip': 8,
    'middle_tip': 12,
    'ring_tip': 16,
    'pinky_tip': 20,
    'thumb_ip': 3,
    'index_pip': 6,
    'middle_pip': 10,
    'ring_pip': 14,
    'pinky_pip': 18
}
