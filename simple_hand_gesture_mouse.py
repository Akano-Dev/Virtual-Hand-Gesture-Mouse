"""
Simplified Virtual Hand Gesture Mouse - Main Application
Compatible with Python 3.13
"""

import cv2
import time
import sys
from simple_hand_tracker import SimpleHandTracker
from gesture_detector import GestureDetector
from mouse_controller import MouseController
from config import *

class SimpleHandGestureMouse:
    def __init__(self):
        """Initialize the simplified hand gesture mouse application"""
        self.hand_tracker = SimpleHandTracker()
        self.gesture_detector = GestureDetector()
        self.mouse_controller = MouseController()
        
        # Application state
        self.running = False
        self.calibration_mode = True
        self.show_help = True
        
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
    
    def draw_ui(self, frame):
        """Draw user interface elements"""
        # Draw status information
        status_info = self.mouse_controller.get_status_info()
        
        # Status text
        status_text = [
            f"Calibrated: {'Yes' if status_info['calibrated'] else 'No'}",
            f"Smooth Movement: {'On' if status_info['smooth_movement'] else 'Off'}",
            f"Calibration Frames: {status_info['calibration_frames']}/{CALIBRATION_FRAMES}",
            f"FPS: {self.fps_counter}",
            f"Hand Detected: {'Yes' if self.hand_tracker.is_hand_visible() else 'No'}"
        ]
        
        y_offset = 90
        for text in status_text:
            cv2.putText(frame, text, (10, y_offset), cv2.FONT_HERSHEY_SIMPLEX, 
                        0.5, COLORS['gesture_text'], 1)
            y_offset += 20
        
        # Draw help text
        if self.show_help:
            help_text = [
                "Controls:",
                "Q - Quit",
                "C - Toggle Calibration",
                "R - Reset Calibration", 
                "S - Toggle Smooth Movement",
                "H - Toggle Help"
            ]
            
            y_offset = 250
            for text in help_text:
                cv2.putText(frame, text, (CAMERA_WIDTH - 200, y_offset), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, COLORS['gesture_text'], 1)
                y_offset += 20
        
        # Draw calibration instructions
        if self.calibration_mode and not status_info['calibrated']:
            cv2.putText(frame, "CALIBRATION MODE", (CAMERA_WIDTH//2 - 100, 50), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
            cv2.putText(frame, "Move your hand around to calibrate", (CAMERA_WIDTH//2 - 150, 80), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 1)
        
        # Draw instructions
        instructions = [
            "Show your hand to the camera",
            "Point with your finger to move cursor",
            "Pinch gestures for clicks (experimental)"
        ]
        
        y_offset = 120
        for instruction in instructions:
            cv2.putText(frame, instruction, (10, y_offset), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 0), 1)
            y_offset += 15
    
    def handle_keyboard_input(self, key):
        """Handle keyboard input"""
        if key == ord('q') or key == ord('Q'):
            return False  # Quit
        elif key == ord('c') or key == ord('C'):
            self.calibration_mode = not self.calibration_mode
            if self.calibration_mode:
                self.mouse_controller.reset_calibration()
        elif key == ord('r') or key == ord('R'):
            self.mouse_controller.reset_calibration()
            self.gesture_detector.reset()
        elif key == ord('s') or key == ord('S'):
            smooth = self.mouse_controller.toggle_smooth_movement()
            print(f"Smooth movement: {'On' if smooth else 'Off'}")
        elif key == ord('h') or key == ord('H'):
            self.show_help = not self.show_help
        return True  # Continue
    
    def update_fps(self):
        """Update FPS counter"""
        self.fps_counter += 1
        current_time = time.time()
        if current_time - self.fps_start_time >= 1.0:
            self.fps_counter = 0
            self.fps_start_time = current_time
    
    def run(self):
        """Main application loop"""
        print("Starting Simplified Virtual Hand Gesture Mouse...")
        print("Press 'q' to quit, 'h' for help")
        print("Note: This is a simplified version without MediaPipe")
        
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
                
                # Handle calibration
                if self.calibration_mode:
                    if self.mouse_controller.calibrate_screen_mapping(self.hand_tracker):
                        print("Calibration complete!")
                        self.calibration_mode = False
                else:
                    # Detect gestures
                    gesture = self.gesture_detector.detect_gestures(self.hand_tracker)
                    gesture_info = self.gesture_detector.get_gesture_info()
                    
                    # Control mouse
                    if self.hand_tracker.is_hand_visible():
                        # Move cursor
                        screen_pos = self.mouse_controller.map_hand_to_screen(self.hand_tracker)
                        self.mouse_controller.move_cursor(screen_pos)
                        
                        # Handle clicks and scrolls (simplified)
                        if gesture in [GESTURES['LEFT_CLICK'], GESTURES['RIGHT_CLICK'], GESTURES['DOUBLE_CLICK']]:
                            self.mouse_controller.perform_click(gesture)
                        elif gesture in [GESTURES['SCROLL_UP'], GESTURES['SCROLL_DOWN']]:
                            self.mouse_controller.perform_scroll(gesture)
                    
                    # Draw gesture information
                    self.gesture_detector.draw_gesture_info(frame, gesture_info)
                
                # Draw UI elements
                self.hand_tracker.draw_landmarks(frame)
                self.mouse_controller.draw_cursor_position(frame)
                self.draw_ui(frame)
                
                # Update FPS
                self.update_fps()
                
                # Display frame
                cv2.imshow('Simplified Virtual Hand Gesture Mouse', frame)
                
                # Handle keyboard input
                key = cv2.waitKey(1) & 0xFF
                if key != 255:  # Key pressed
                    self.running = self.handle_keyboard_input(key)
                    
        except KeyboardInterrupt:
            print("\nApplication interrupted by user")
        except Exception as e:
            print(f"Error in main loop: {e}")
        finally:
            # Cleanup
            cap.release()
            cv2.destroyAllWindows()
            self.hand_tracker.release()
            print("Application closed")

def main():
    """Main entry point"""
    app = SimpleHandGestureMouse()
    app.run()

if __name__ == "__main__":
    main()
