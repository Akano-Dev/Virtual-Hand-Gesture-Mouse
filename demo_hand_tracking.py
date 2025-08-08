"""
Demo script for hand tracking and gesture detection
This script shows hand landmarks and detected gestures without controlling the mouse
"""

import cv2
import time
from hand_tracker import HandTracker
from gesture_detector import GestureDetector
from config import *

class HandTrackingDemo:
    def __init__(self):
        """Initialize the demo"""
        self.hand_tracker = HandTracker()
        self.gesture_detector = GestureDetector()
        self.running = False
        
        # Performance tracking
        self.fps_counter = 0
        self.fps_start_time = time.time()
        
    def initialize_camera(self):
        """Initialize the camera"""
        cap = cv2.VideoCapture(0)
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, CAMERA_WIDTH)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, CAMERA_HEIGHT)
        cap.set(cv2.CAP_PROP_FPS, CAMERA_FPS)
        
        if not cap.isOpened():
            print("Error: Could not open camera")
            return None
            
        return cap
    
    def draw_demo_info(self, frame):
        """Draw demo information on frame"""
        # Title
        cv2.putText(frame, "Hand Tracking Demo", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        
        # Instructions
        instructions = [
            "Show your hand to the camera",
            "Try different gestures:",
            "- Pinch thumb + index for left click",
            "- Pinch thumb + middle for right click", 
            "- Pinch thumb + ring for double click",
            "- Move pinky up/down for scroll",
            "",
            "Press 'q' to quit"
        ]
        
        y_offset = 70
        for instruction in instructions:
            cv2.putText(frame, instruction, (10, y_offset), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            y_offset += 20
        
        # FPS
        cv2.putText(frame, f"FPS: {self.fps_counter}", (CAMERA_WIDTH - 100, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
    
    def draw_gesture_info(self, frame, gesture_info):
        """Draw detailed gesture information"""
        if not self.hand_tracker.is_hand_visible():
            cv2.putText(frame, "No hand detected", (CAMERA_WIDTH//2 - 100, CAMERA_HEIGHT - 50), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
            return
        
        # Draw gesture info
        gesture_text = f"Gesture: {gesture_info['description']}"
        cv2.putText(frame, gesture_text, (CAMERA_WIDTH//2 - 100, CAMERA_HEIGHT - 80), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
        
        # Draw finger distances for debugging
        if self.hand_tracker.landmarks:
            # Thumb to index distance
            thumb_index_dist = self.hand_tracker.calculate_distance('thumb_tip', 'index_tip')
            cv2.putText(frame, f"Thumb-Index: {thumb_index_dist:.3f}", (10, CAMERA_HEIGHT - 60), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            
            # Thumb to middle distance
            thumb_middle_dist = self.hand_tracker.calculate_distance('thumb_tip', 'middle_tip')
            cv2.putText(frame, f"Thumb-Middle: {thumb_middle_dist:.3f}", (10, CAMERA_HEIGHT - 40), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            
            # Thumb to ring distance
            thumb_ring_dist = self.hand_tracker.calculate_distance('thumb_tip', 'ring_tip')
            cv2.putText(frame, f"Thumb-Ring: {thumb_ring_dist:.3f}", (10, CAMERA_HEIGHT - 20), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    
    def update_fps(self):
        """Update FPS counter"""
        self.fps_counter += 1
        current_time = time.time()
        if current_time - self.fps_start_time >= 1.0:
            self.fps_counter = 0
            self.fps_start_time = current_time
    
    def run(self):
        """Main demo loop"""
        print("Starting Hand Tracking Demo...")
        print("Press 'q' to quit")
        
        cap = self.initialize_camera()
        if not cap:
            return
        
        self.running = True
        
        try:
            while self.running:
                ret, frame = cap.read()
                if not ret:
                    print("Error: Could not read frame")
                    break
                
                # Process frame
                self.hand_tracker.process_frame(frame)
                
                # Detect gestures
                gesture = self.gesture_detector.detect_gestures(self.hand_tracker)
                gesture_info = self.gesture_detector.get_gesture_info()
                
                # Draw UI elements
                self.hand_tracker.draw_landmarks(frame)
                self.gesture_detector.draw_gesture_info(frame, gesture_info)
                self.draw_demo_info(frame)
                self.draw_gesture_info(frame, gesture_info)
                
                # Update FPS
                self.update_fps()
                
                # Display frame
                cv2.imshow('Hand Tracking Demo', frame)
                
                # Handle keyboard input
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q') or key == ord('Q'):
                    break
                    
        except KeyboardInterrupt:
            print("\nDemo interrupted by user")
        except Exception as e:
            print(f"Error in demo loop: {e}")
        finally:
            # Cleanup
            cap.release()
            cv2.destroyAllWindows()
            self.hand_tracker.release()
            print("Demo closed")

def main():
    """Main entry point"""
    demo = HandTrackingDemo()
    demo.run()

if __name__ == "__main__":
    main()
