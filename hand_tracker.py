"""
Hand tracking module using MediaPipe
"""

import cv2
import mediapipe as mp
import numpy as np
from config import *

class HandTracker:
    def __init__(self):
        """Initialize the hand tracker with MediaPipe"""
        self.mp_hands = mp.solutions.hands
        self.mp_drawing = mp.solutions.drawing_utils
        self.mp_drawing_styles = mp.solutions.drawing_styles
        
        # Initialize MediaPipe Hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=MAX_NUM_HANDS,
            min_detection_confidence=HAND_DETECTION_CONFIDENCE,
            min_tracking_confidence=HAND_TRACKING_CONFIDENCE
        )
        
        self.landmarks = None
        self.hand_landmarks = None
        self.hand_visible = False
        
    def process_frame(self, frame):
        """Process a frame and detect hand landmarks"""
        # Convert BGR to RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Process the frame
        results = self.hands.process(rgb_frame)
        
        # Extract landmarks
        if results.multi_hand_landmarks:
            self.hand_landmarks = results.multi_hand_landmarks[0]
            self.landmarks = self._extract_landmarks(self.hand_landmarks, frame.shape)
            self.hand_visible = True
        else:
            self.hand_landmarks = None
            self.landmarks = None
            self.hand_visible = False
            
        return results
    
    def _extract_landmarks(self, hand_landmarks, frame_shape):
        """Extract normalized landmark coordinates"""
        landmarks = []
        height, width = frame_shape[:2]
        
        for landmark in hand_landmarks.landmark:
            x = int(landmark.x * width)
            y = int(landmark.y * height)
            landmarks.append((x, y))
            
        return landmarks
    
    def get_finger_position(self, finger_name):
        """Get the position of a specific finger"""
        if not self.hand_visible or not self.landmarks:
            return None
            
        finger_index = FINGER_INDICES.get(finger_name)
        if finger_index is not None and finger_index < len(self.landmarks):
            return self.landmarks[finger_index]
        return None
    
    def get_hand_center(self):
        """Get the center position of the hand"""
        if not self.hand_visible or not self.landmarks:
            return None
            
        # Use wrist position (landmark 0) as hand center
        return self.landmarks[0]
    
    def get_normalized_position(self, finger_name):
        """Get normalized position (0-1) of a finger relative to frame"""
        if not self.hand_visible or not self.landmarks:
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
        if self.hand_landmarks and DRAW_HAND_LANDMARKS:
            self.mp_drawing.draw_landmarks(
                frame,
                self.hand_landmarks,
                self.mp_hands.HAND_CONNECTIONS,
                self.mp_drawing_styles.get_default_hand_landmarks_style(),
                self.mp_drawing_styles.get_default_hand_connections_style()
            )
        
        # Highlight index finger for cursor control
        if self.hand_visible:
            index_pos = self.get_finger_position('index_tip')
            if index_pos:
                cv2.circle(frame, index_pos, 8, COLORS['index_finger'], -1)
                cv2.circle(frame, index_pos, 10, COLORS['index_finger'], 2)
    
    def is_hand_visible(self):
        """Check if hand is currently visible"""
        return self.hand_visible
    
    def release(self):
        """Release resources"""
        self.hands.close()
