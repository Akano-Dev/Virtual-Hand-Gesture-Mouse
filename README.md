# Virtual Hand Gesture Mouse

A Python-based application that allows you to control your computer mouse using hand gestures captured through your webcam. This project uses computer vision and machine learning to track hand movements and translate them into mouse cursor movements and clicks.

## Features

- **Hand Tracking**: Real-time hand detection and tracking using MediaPipe
- **Mouse Control**: Move cursor with index finger tip
- **Click Gestures**: 
  - Left click: Thumb and index finger pinch
  - Right click: Thumb and middle finger pinch
  - Double click: Thumb and ring finger pinch
- **Scroll Control**: Use pinky finger for vertical scrolling
- **Smooth Movement**: Interpolated cursor movement for natural feel
- **Calibration**: Automatic screen boundary mapping
- **Visual Feedback**: Real-time gesture recognition display

## Requirements

- Python 3.7+
- Webcam
- Windows 10/11 (for mouse control)

## Installation

1. Clone or download this project
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the main application:
   ```bash
   python hand_gesture_mouse.py
   ```

2. Position your hand in front of the webcam
3. Use the following gestures:
   - **Move cursor**: Point with your index finger
   - **Left click**: Pinch thumb and index finger
   - **Right click**: Pinch thumb and middle finger
   - **Double click**: Pinch thumb and ring finger
   - **Scroll**: Move pinky finger up/down

4. Press 'q' to quit the application

## Controls

- **Q**: Quit application
- **C**: Toggle calibration mode
- **R**: Reset calibration
- **S**: Toggle smooth movement

## Configuration

You can adjust settings in `config.py`:
- Frame dimensions
- Hand detection confidence
- Movement sensitivity
- Click detection thresholds

## Troubleshooting

- Ensure good lighting for hand detection
- Keep your hand clearly visible to the camera
- Adjust sensitivity if movement feels too fast/slow
- Check webcam permissions if camera doesn't work

## Project Structure

```
├── hand_gesture_mouse.py    # Main application
├── hand_tracker.py          # Hand detection and tracking
├── mouse_controller.py      # Mouse control logic
├── gesture_detector.py      # Gesture recognition
├── config.py               # Configuration settings
├── requirements.txt         # Dependencies
└── README.md              # This file
```

## License

This project is open source and available under the MIT License.
