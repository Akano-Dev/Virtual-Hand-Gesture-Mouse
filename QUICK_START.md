# Quick Start Guide

## Prerequisites
- Python 3.7 or higher
- Webcam
- Windows 10/11 (for mouse control)

## Installation (5 minutes)

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Test the installation:**
   ```bash
   python test_installation.py
   ```

3. **Try the demo (optional):**
   ```bash
   python demo_hand_tracking.py
   ```

## Running the Application

1. **Start the main application:**
   ```bash
   python hand_gesture_mouse.py
   ```

2. **Calibration:**
   - The app starts in calibration mode
   - Move your hand around the camera view for 30 frames
   - Wait for "Calibration complete!" message

3. **Using the gestures:**
   - **Move cursor:** Point with your index finger
   - **Left click:** Pinch thumb and index finger
   - **Right click:** Pinch thumb and middle finger
   - **Double click:** Pinch thumb and ring finger
   - **Scroll:** Move pinky finger up/down

## Controls
- **Q:** Quit application
- **C:** Toggle calibration mode
- **R:** Reset calibration
- **S:** Toggle smooth movement
- **H:** Toggle help display

## Troubleshooting

### Camera not working?
- Check if your webcam is connected and not in use by another application
- Try running `python test_installation.py` to verify camera access

### Hand not detected?
- Ensure good lighting
- Keep your hand clearly visible to the camera
- Try the demo first: `python demo_hand_tracking.py`

### Mouse not responding?
- Make sure calibration is complete
- Check if the app has permission to control your mouse
- Try resetting calibration with 'R' key

### Performance issues?
- Reduce camera resolution in `config.py`
- Disable smooth movement with 'S' key
- Close other applications using the camera

## Tips for Best Results

1. **Lighting:** Use good, even lighting without shadows
2. **Distance:** Keep your hand 20-50cm from the camera
3. **Background:** Use a plain, non-reflective background
4. **Hand position:** Keep your palm facing the camera
5. **Calibration:** Move your hand to all corners during calibration

## Next Steps

- Adjust sensitivity in `config.py`
- Customize gestures in `gesture_detector.py`
- Add new features to `mouse_controller.py`
- Modify visual feedback in `hand_tracker.py`
