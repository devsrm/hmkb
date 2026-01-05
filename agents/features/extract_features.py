import json
import sys
import numpy as np

# -------------------------------
# Configuration
# -------------------------------
EXPECTED_FRAMES = 60      # expected frames for good capture
EMBEDDING_SIZE = 64       # fixed-size embedding

# -------------------------------
# Read input from stdin
# -------------------------------
try:
    payload = json.load(sys.stdin)
except Exception:
    print(json.dumps({"error": "INVALID_JSON_INPUT"}))
    sys.exit(1)

if "landmarks" not in payload or "gesture_id" not in payload:
    print(json.dumps({"error": "MISSING_REQUIRED_FIELDS"}))
    sys.exit(1)

frames = payload["landmarks"]
gesture_id = payload["gesture_id"]

if len(frames) == 0:
    print(json.dumps({"error": "NO_FRAMES_CAPTURED"}))
    sys.exit(1)

# -------------------------------
# Normalize landmarks per frame
# -------------------------------
def normalize_frame(frame):
    arr = np.array(frame)  # shape (21, 3)
    mean = arr.mean(axis=0)
    std = arr.std(axis=0) + 1e-6
    return (arr - mean) / std

normalized_frames = [normalize_frame(f) for f in frames]

# -------------------------------
# Flatten + temporal average
# -------------------------------
flattened = [f.flatten() for f in normalized_frames]
mean_vector = np.mean(flattened, axis=0)

# -------------------------------
# Resize to fixed embedding size
# -------------------------------
if len(mean_vector) >= EMBEDDING_SIZE:
    embedding = mean_vector[:EMBEDDING_SIZE]
else:
    embedding = np.pad(
        mean_vector,
        (0, EMBEDDING_SIZE - len(mean_vector)),
        mode="constant"
    )

# -------------------------------
# Confidence score
# -------------------------------
confidence = min(1.0, len(frames) / EXPECTED_FRAMES)

# -------------------------------
# Output JSON
# -------------------------------
output = {
    "agent": "gesture.features",
    "version": "0.1",
    "gesture_id": gesture_id,
    "frame_count": len(frames),
    "embedding": embedding.tolist(),
    "confidence": round(confidence, 3)
}

print(json.dumps(output))
