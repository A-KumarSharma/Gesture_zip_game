# 🎮 Gesture Zip Game

Control a sliding puzzle game using hand gestures!

## 🚀 Quick Start

### Option 1: Auto Setup
```bash
python3 setup.py
```

### Option 2: Manual Run
```bash
pip3 install --break-system-packages opencv-python mediapipe
python3 gesture_zip_simple.py
```

### Option 3: Create Executable
```bash
python3 build_exe.py
./dist/GestureZipGame
```
<img width="800" height="600" alt="cover_image" src="https://github.com/user-attachments/assets/7f85253d-a9f8-40fe-89b0-1304af3618dc" />

# Demo video 
[Screencast from 2025-08-31 12-16-12.webm](https://github.com/user-attachments/assets/335dc159-bba1-452a-b9cc-ba47325c30e0)



## 🎯 How to Play

1. **👆 Point** with your index finger
2. **🤏 Pinch** (bring thumb and index finger together) to click
3. **🎯 Goal:** Arrange numbers 1-8 in order
4. **❌ Press 'q'** in camera window to quit

## 📋 Requirements

- Python 3.6+
- Webcam
- opencv-python
- mediapipe

## 📁 Files

- `zip.py` - Main game logic
- `gesture_zip_simple.py` - Gesture controller
- `setup.py` - Auto installer
- `build_exe.py` - Create executable
