"""
Gesture detection module for hand gesture recognition
"""

import time
import numpy as np
import cv2
from config import *

class GestureDetector:
    def __init__(self):
        """Initialize gesture detector"""
        self.last_gesture_time = 0
        self.current_gesture = GESTURES['NO_GESTURE']
        self.gesture_history = []
        self.scroll_start_y = None
        self.last_pinky_y = None
        
    def detect_gestures(self, hand_tracker):
        """Detect gestures from hand landmarks"""
        if not hand_tracker.is_hand_visible():
            self.current_gesture = GESTURES['NO_GESTURE']
            return self.current_gesture
            
        current_time = time.time()
        
        # Check for pinch gestures
        pinch_gesture = self._detect_pinch_gestures(hand_tracker)
        if pinch_gesture and (current_time - self.last_gesture_time) > GESTURE_COOLDOWN:
            self.current_gesture = pinch_gesture
            self.last_gesture_time = current_time
            return self.current_gesture
            
        # Check for scroll gestures
        scroll_gesture = self._detect_scroll_gestures(hand_tracker)
        if scroll_gesture:
            self.current_gesture = scroll_gesture
            return self.current_gesture
            
        # No gesture detected
        self.current_gesture = GESTURES['NO_GESTURE']
        return self.current_gesture
    
    def _detect_pinch_gestures(self, hand_tracker):
        """Detect pinch-based gestures (clicks)"""
        # Left click: thumb and index finger pinch
        thumb_index_dist = hand_tracker.calculate_distance('thumb_tip', 'index_tip')
        if thumb_index_dist < PINCH_THRESHOLD:
            return GESTURES['LEFT_CLICK']
            
        # Right click: thumb and middle finger pinch
        thumb_middle_dist = hand_tracker.calculate_distance('thumb_tip', 'middle_tip')
        if thumb_middle_dist < PINCH_THRESHOLD:
            return GESTURES['RIGHT_CLICK']
            
        # Double click: thumb and ring finger pinch
        thumb_ring_dist = hand_tracker.calculate_distance('thumb_tip', 'ring_tip')
        if thumb_ring_dist < PINCH_THRESHOLD:
            return GESTURES['DOUBLE_CLICK']
            
        return None
    
    def _detect_scroll_gestures(self, hand_tracker):
        """Detect scroll gestures using pinky finger"""
        pinky_pos = hand_tracker.get_finger_position('pinky_tip')
        if not pinky_pos:
            self.scroll_start_y = None
            self.last_pinky_y = None
            return None
            
        current_y = pinky_pos[1]
        
        # Initialize scroll tracking
        if self.scroll_start_y is None:
            self.scroll_start_y = current_y
            self.last_pinky_y = current_y
            return None
            
        # Calculate vertical movement
        y_movement = current_y - self.last_pinky_y
        total_movement = current_y - self.scroll_start_y
        
        # Detect scroll direction based on movement
        if abs(y_movement) > 10:  # Minimum movement threshold
            if y_movement < -5:  # Moving up
                self.last_pinky_y = current_y
                return GESTURES['SCROLL_UP']
            elif y_movement > 5:  # Moving down
                self.last_pinky_y = current_y
                return GESTURES['SCROLL_DOWN']
                
        # Reset if pinky finger is too close to starting position
        if abs(total_movement) < 20:
            self.scroll_start_y = current_y
            
        self.last_pinky_y = current_y
        return None
    
    def get_gesture_info(self):
        """Get information about the current gesture"""
        gesture_info = {
            'gesture': self.current_gesture,
            'description': self._get_gesture_description(self.current_gesture)
        }
        return gesture_info
    
    def _get_gesture_description(self, gesture):
        """Get human-readable description of gesture"""
        descriptions = {
            GESTURES['LEFT_CLICK']: 'Left Click',
            GESTURES['RIGHT_CLICK']: 'Right Click',
            GESTURES['DOUBLE_CLICK']: 'Double Click',
            GESTURES['SCROLL_UP']: 'Scroll Up',
            GESTURES['SCROLL_DOWN']: 'Scroll Down',
            GESTURES['NO_GESTURE']: 'No Gesture'
        }
        return descriptions.get(gesture, 'Unknown')
    
    def draw_gesture_info(self, frame, gesture_info):
        """Draw gesture information on the frame"""
        if not DRAW_GESTURE_INFO:
            return
            
        # Draw gesture text
        text = f"Gesture: {gesture_info['description']}"
        cv2.putText(frame, text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 
                    0.7, COLORS['gesture_text'], 2)
        
        # Highlight detected pinch
        if gesture_info['gesture'] in [GESTURES['LEFT_CLICK'], GESTURES['RIGHT_CLICK'], GESTURES['DOUBLE_CLICK']]:
            # Draw a circle around the pinch area
            cv2.circle(frame, (CAMERA_WIDTH//2, CAMERA_HEIGHT//2), 50, COLORS['pinch_detected'], 3)
            
    def reset(self):
        """Reset gesture detector state"""
        self.last_gesture_time = 0
        self.current_gesture = GESTURES['NO_GESTURE']
        self.scroll_start_y = None
        self.last_pinky_y = None
