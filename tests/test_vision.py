import sys
import os
import cv2  # Add this import
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))  # Add project root to path
from app.utils.vision_utils import detect_emotion

def test_detect_emotion():
    cap = cv2.VideoCapture(0)
    ret, frame = cap.read()
    assert ret, "Failed to capture frame"
    emotion = detect_emotion(frame)
    valid_emotions = ['angry', 'disgust', 'fear', 'happy', 'neutral', 'sad', 'surprise']
    assert emotion in valid_emotions, f"Invalid emotion: {emotion}"
    cap.release()
    print("Vision test passed")

if __name__ == "__main__":
    test_detect_emotion()