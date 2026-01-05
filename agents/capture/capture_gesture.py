import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"

import cv2
import mediapipe as mp
import json
import time
import uuid
import sys
import argparse

# -------------------------------
# Args
# -------------------------------
parser = argparse.ArgumentParser()
parser.add_argument("--visual", action="store_true", help="Show webcam and landmarks")
args = parser.parse_args()

# -------------------------------
# Config
# -------------------------------
CAPTURE_SECONDS = 10
CAMERA_INDEX = 0

# -------------------------------
# MediaPipe
# -------------------------------
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.6,
    min_tracking_confidence=0.6
)

# -------------------------------
# Camera
# -------------------------------
cap = cv2.VideoCapture(CAMERA_INDEX)

if not cap.isOpened():
    sys.stderr.write("ERROR: CAMERA_NOT_AVAILABLE\n")
    sys.exit(1)

gesture_frames = []
start_time = time.time()

# -------------------------------
# Capture loop
# -------------------------------
while time.time() - start_time < CAPTURE_SECONDS:
    ret, frame = cap.read()
    if not ret:
        break

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for hand in result.multi_hand_landmarks:
            landmarks = []
            for lm in hand.landmark:
                landmarks.append([lm.x, lm.y, lm.z])
            gesture_frames.append(landmarks)

            # Draw landmarks if visual mode
            if args.visual:
                mp_draw.draw_landmarks(
                    frame,
                    hand,
                    mp_hands.HAND_CONNECTIONS
                )

    if args.visual:
        cv2.imshow("Gesture Capture (Press Q to quit)", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

# -------------------------------
# Cleanup
# -------------------------------
cap.release()
hands.close()
cv2.destroyAllWindows()

# -------------------------------
# Output JSON (HEADLESS SAFE)
# -------------------------------
output = {
    "agent": "gesture.capture",
    "version": "0.1",
    "gesture_id": f"g-{uuid.uuid4().hex[:8]}",
    "frame_count": len(gesture_frames),
    "landmarks": gesture_frames
}

sys.stdout.write(json.dumps(output))
sys.stdout.flush()
