"""
Simplified hand tracking using basic OpenCV techniques
Compatible with Python 3.13
"""

import cv2
import numpy as np
from config import *

class SimpleHandTracker:
    def __init__(self):
        """Initialize the simplified hand tracker"""
        self.hand_visible = False
        self.hand_center = None
        self.finger_tip = None
        
        # Color range for skin detection (HSV)
        self.lower_skin = np.array([0, 20, 70], dtype=np.uint8)
        self.upper_skin = np.array([20, 255, 255], dtype=np.uint8)
        
        # Background subtractor for motion detection
        self.bg_subtractor = cv2.createBackgroundSubtractorMOG2(
            history=500, varThreshold=50, detectShadows=False
        )
        
    def process_frame(self, frame):
        """Process a frame and detect hand"""
        # Convert to HSV for better skin detection
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Create skin mask
        skin_mask = cv2.inRange(hsv, self.lower_skin, self.upper_skin)
        
        # Apply morphological operations to clean up the mask
        kernel = np.ones((5, 5), np.uint8)
        skin_mask = cv2.morphologyEx(skin_mask, cv2.MORPH_OPEN, kernel)
        skin_mask = cv2.morphologyEx(skin_mask, cv2.MORPH_CLOSE, kernel)
        
        # Find contours
        contours, _ = cv2.findContours(skin_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        # Find the largest contour (likely the hand)
        if contours:
            largest_contour = max(contours, key=cv2.contourArea)
            area = cv2.contourArea(largest_contour)
            
            # Only consider contours with sufficient area
            if area > 5000:  # Adjust threshold as needed
                self.hand_visible = True
                
                # Get hand center
                M = cv2.moments(largest_contour)
                if M["m00"] != 0:
                    cx = int(M["m10"] / M["m00"])
                    cy = int(M["m01"] / M["m00"])
                    self.hand_center = (cx, cy)
                
                # Find finger tip (highest point of the contour)
                topmost = tuple(largest_contour[largest_contour[:, :, 1].argmin()][0])
                self.finger_tip = topmost
                
                return True
        
        self.hand_visible = False
        self.hand_center = None
        self.finger_tip = None
        return False
    
    def get_finger_position(self, finger_name):
        """Get the position of a specific finger (simplified)"""
        if not self.hand_visible:
            return None
            
        if finger_name == 'index_tip':
            return self.finger_tip
        elif finger_name == 'thumb_tip':
            # Approximate thumb position
            if self.hand_center and self.finger_tip:
                # Thumb is typically to the left of index finger
                return (self.finger_tip[0] - 30, self.finger_tip[1])
        elif finger_name == 'middle_tip':
            # Approximate middle finger position
            if self.finger_tip:
                return (self.finger_tip[0] + 20, self.finger_tip[1] - 10)
        elif finger_name == 'ring_tip':
            # Approximate ring finger position
            if self.finger_tip:
                return (self.finger_tip[0] + 40, self.finger_tip[1] - 5)
        elif finger_name == 'pinky_tip':
            # Approximate pinky finger position
            if self.finger_tip:
                return (self.finger_tip[0] + 60, self.finger_tip[1])
                
        return None
    
    def get_normalized_position(self, finger_name):
        """Get normalized position (0-1) of a finger relative to frame"""
        if not self.hand_visible:
            return None
            
        finger_pos = self.get_finger_position(finger_name)
        if finger_pos:
            x_norm = finger_pos[0] / CAMERA_WIDTH
            y_norm = finger_pos[1] / CAMERA_HEIGHT
            return (x_norm, y_norm)
        return None
    
    def calculate_distance(self, finger1, finger2):
        """Calculate distance between two fingers"""
        pos1 = self.get_finger_position(finger1)
        pos2 = self.get_finger_position(finger2)
        
        if pos1 and pos2:
            distance = np.sqrt((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2)
            # Normalize by frame diagonal
            frame_diagonal = np.sqrt(CAMERA_WIDTH**2 + CAMERA_HEIGHT**2)
            return distance / frame_diagonal
        return float('inf')
    
    def draw_landmarks(self, frame):
        """Draw hand landmarks on the frame"""
        if self.hand_visible and self.hand_center:
            # Draw hand center
            cv2.circle(frame, self.hand_center, 10, COLORS['hand_landmarks'], -1)
            
            # Draw finger tip
            if self.finger_tip:
                cv2.circle(frame, self.finger_tip, 8, COLORS['index_finger'], -1)
                cv2.circle(frame, self.finger_tip, 10, COLORS['index_finger'], 2)
                
                # Draw approximate finger positions
                for finger_name in ['thumb_tip', 'middle_tip', 'ring_tip', 'pinky_tip']:
                    pos = self.get_finger_position(finger_name)
                    if pos:
                        cv2.circle(frame, pos, 5, COLORS['hand_landmarks'], -1)
    
    def is_hand_visible(self):
        """Check if hand is currently visible"""
        return self.hand_visible
    
    def release(self):
        """Release resources"""
        pass
