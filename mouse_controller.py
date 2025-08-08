"""
Mouse control module using PyAutoGUI
"""

import pyautogui
import numpy as np
import time
import cv2
from config import *

class MouseController:
    def __init__(self):
        """Initialize mouse controller"""
        # Get screen dimensions
        self.screen_width, self.screen_height = pyautogui.size()
        
        # Mouse control settings
        self.smooth_movement = True
        self.last_cursor_pos = None
        self.calibration_data = []
        self.is_calibrated = False
        
        # Disable PyAutoGUI failsafe (optional)
        pyautogui.FAILSAFE = False
        
        # Initialize cursor position
        self.current_x = self.screen_width // 2
        self.current_y = self.screen_height // 2
        
    def calibrate_screen_mapping(self, hand_tracker):
        """Calibrate screen mapping by collecting hand positions"""
        if len(self.calibration_data) >= CALIBRATION_FRAMES:
            self.is_calibrated = True
            return True
            
        if hand_tracker.is_hand_visible():
            index_pos = hand_tracker.get_normalized_position('index_tip')
            if index_pos:
                self.calibration_data.append(index_pos)
                
        return False
    
    def reset_calibration(self):
        """Reset calibration data"""
        self.calibration_data = []
        self.is_calibrated = False
    
    def map_hand_to_screen(self, hand_tracker):
        """Map hand position to screen coordinates"""
        if not hand_tracker.is_hand_visible():
            return None
            
        index_pos = hand_tracker.get_normalized_position('index_tip')
        if not index_pos:
            return None
            
        # Apply screen margins
        margin_x = SCREEN_MARGIN / self.screen_width
        margin_y = SCREEN_MARGIN / self.screen_height
        
        # Map normalized coordinates to screen coordinates
        screen_x = int(index_pos[0] * (self.screen_width - 2 * SCREEN_MARGIN) + SCREEN_MARGIN)
        screen_y = int(index_pos[1] * (self.screen_height - 2 * SCREEN_MARGIN) + SCREEN_MARGIN)
        
        # Clamp to screen boundaries
        screen_x = max(0, min(screen_x, self.screen_width - 1))
        screen_y = max(0, min(screen_y, self.screen_height - 1))
        
        return (screen_x, screen_y)
    
    def move_cursor(self, target_pos):
        """Move cursor to target position with smoothing"""
        if not target_pos:
            return
            
        target_x, target_y = target_pos
        
        # Apply dead zone
        if self.last_cursor_pos:
            dx = abs(target_x - self.last_cursor_pos[0])
            dy = abs(target_y - self.last_cursor_pos[1])
            if dx < DEAD_ZONE * self.screen_width and dy < DEAD_ZONE * self.screen_height:
                return
        
        # Apply smoothing
        if self.smooth_movement and self.last_cursor_pos:
            alpha = MOVEMENT_SMOOTHING
            target_x = int(alpha * target_x + (1 - alpha) * self.last_cursor_pos[0])
            target_y = int(alpha * target_y + (1 - alpha) * self.last_cursor_pos[1])
        
        # Move cursor
        try:
            pyautogui.moveTo(target_x, target_y, duration=0.01)
            self.last_cursor_pos = (target_x, target_y)
            self.current_x = target_x
            self.current_y = target_y
        except Exception as e:
            print(f"Error moving cursor: {e}")
    
    def perform_click(self, gesture):
        """Perform mouse click based on gesture"""
        if not self.is_calibrated:
            return
            
        try:
            if gesture == GESTURES['LEFT_CLICK']:
                pyautogui.click(button='left')
            elif gesture == GESTURES['RIGHT_CLICK']:
                pyautogui.click(button='right')
            elif gesture == GESTURES['DOUBLE_CLICK']:
                pyautogui.doubleClick(button='left')
        except Exception as e:
            print(f"Error performing click: {e}")
    
    def perform_scroll(self, gesture):
        """Perform scroll action based on gesture"""
        if not self.is_calibrated:
            return
            
        try:
            scroll_amount = 3  # Scroll amount
            if gesture == GESTURES['SCROLL_UP']:
                pyautogui.scroll(scroll_amount)
            elif gesture == GESTURES['SCROLL_DOWN']:
                pyautogui.scroll(-scroll_amount)
        except Exception as e:
            print(f"Error performing scroll: {e}")
    
    def toggle_smooth_movement(self):
        """Toggle smooth movement on/off"""
        self.smooth_movement = not self.smooth_movement
        return self.smooth_movement
    
    def get_cursor_position(self):
        """Get current cursor position"""
        return (self.current_x, self.current_y)
    
    def draw_cursor_position(self, frame):
        """Draw cursor position on frame"""
        if not DRAW_CURSOR_POSITION:
            return
            
        if self.last_cursor_pos:
            # Map screen coordinates back to camera coordinates for display
            screen_x, screen_y = self.last_cursor_pos
            
            # Convert to camera coordinates (approximate)
            cam_x = int((screen_x - SCREEN_MARGIN) / (self.screen_width - 2 * SCREEN_MARGIN) * CAMERA_WIDTH)
            cam_y = int((screen_y - SCREEN_MARGIN) / (self.screen_height - 2 * SCREEN_MARGIN) * CAMERA_HEIGHT)
            
            # Clamp to camera boundaries
            cam_x = max(0, min(cam_x, CAMERA_WIDTH - 1))
            cam_y = max(0, min(cam_y, CAMERA_HEIGHT - 1))
            
            # Draw cursor position indicator
            cv2.circle(frame, (cam_x, cam_y), 15, COLORS['cursor_position'], 2)
            cv2.circle(frame, (cam_x, cam_y), 5, COLORS['cursor_position'], -1)
            
            # Draw position text
            text = f"Cursor: ({screen_x}, {screen_y})"
            cv2.putText(frame, text, (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 
                        0.5, COLORS['cursor_position'], 1)
    
    def get_status_info(self):
        """Get status information"""
        return {
            'calibrated': self.is_calibrated,
            'smooth_movement': self.smooth_movement,
            'cursor_position': self.get_cursor_position(),
            'calibration_frames': len(self.calibration_data)
        }
