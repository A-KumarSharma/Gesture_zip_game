import mediapipe as mp
import cv2
import threading
import time
import tkinter as tk
from zip import GridGame

class SimpleGestureZip:
    def __init__(self):
        # Setup game window
        self.root = tk.Tk()
        self.game = GridGame(self.root)
        
        # Gesture setup (from your main.py)
        self.cv = cv2.VideoCapture(0)
        self.hands = mp.solutions.hands.Hands()
        self.drawing_utils = mp.solutions.drawing_utils
        
        # Gesture state
        self.last_click_time = 0
        self.index_y = 0
        
        # Start gesture detection
        self.start_gesture_thread()
    
    def start_gesture_thread(self):
        self.gesture_thread = threading.Thread(target=self.gesture_loop, daemon=True)
        self.gesture_thread.start()
    
    def gesture_loop(self):
        while True:
            try:
                _, frame = self.cv.read()
                frame = cv2.flip(frame, 1)
                frame_height, frame_width, _ = frame.shape
                cv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                output = self.hands.process(cv_frame)
                hand = output.multi_hand_landmarks
                
                if hand:
                    for hand1 in hand:
                        self.drawing_utils.draw_landmarks(frame, hand1)
                        landmarks = hand1.landmark
                        
                        for id, landmark in enumerate(landmarks):
                            x = int(landmark.x * frame_width)
                            y = int(landmark.y * frame_height)
                            
                            if id == 8:  # Index finger
                                cv2.circle(img=frame, center=(x,y), radius=10, color=(0, 255, 255))
                                self.index_y = y
                                
                            if id == 4:  # Thumb
                                cv2.circle(img=frame, center=(x,y), radius=10, color=(0, 255, 255))
                                thumb_y = y
                                
                                # Click detection (from your main.py)
                                if abs(self.index_y - thumb_y) < 30:
                                    current_time = time.time()
                                    if current_time - self.last_click_time > 1:  # 1 second cooldown
                                        self.last_click_time = current_time
                                        cv2.putText(frame, "CLICK!", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 3)
                                        self.process_click(x, y, frame_width, frame_height)
                
                cv2.imshow("Gesture Control", frame)
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
                    
            except Exception as e:
                print(f"Error: {e}")
                time.sleep(0.1)
    
    def process_click(self, x, y, frame_width, frame_height):
        # Map camera coordinates to 3x3 grid
        grid_col = int((x / frame_width) * 3)
        grid_row = int((y / frame_height) * 3)
        
        # Ensure within bounds
        grid_col = max(0, min(grid_col, 2))
        grid_row = max(0, min(grid_row, 2))
        
        print(f"Click at grid: ({grid_row}, {grid_col})")
        
        # Send click to game
        self.root.after(0, lambda: self.game.gesture_click(grid_row, grid_col))
    
    def run(self):
        def on_closing():
            self.cv.release()
            cv2.destroyAllWindows()
            self.root.quit()
        
        self.root.protocol("WM_DELETE_WINDOW", on_closing)
        self.root.mainloop()

if __name__ == "__main__":
    print("Starting Simple Gesture Zip Game...")
    print("1. Point with index finger")
    print("2. Bring thumb close to index finger to click")
    print("3. Press 'q' to close camera")
    
    try:
        game = SimpleGestureZip()
        game.run()
    except ImportError as e:
        print(f"Missing dependency: {e}")
        print("Install with: pip3 install --break-system-packages mediapipe opencv-python")
    except Exception as e:
        print(f"Error: {e}")