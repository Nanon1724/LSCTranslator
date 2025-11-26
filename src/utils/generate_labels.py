import os
import cv2
import numpy as np
import mediapipe as mp
from mediapipe.tasks import python as mp_tasks
from mediapipe.tasks.python.vision import HandLandmarker, HandLandmarkerOptions

# Handle version differences
try:
    from mediapipe.tasks.python.vision import VisionRunningMode as RunningMode
except ImportError:
    from mediapipe.tasks.python.vision import RunningMode

MODEL_PATH = "hand_landmarker.task"
DATA_DIR = "data"
LABEL_DIR = "labels"
SUBSETS = ["train", "val"]

# Create label directories
for subset in SUBSETS:
    os.makedirs(os.path.join(LABEL_DIR, subset), exist_ok=True)

# Initialize MediaPipe Hand Landmarker
base_options = mp_tasks.BaseOptions(model_asset_path=MODEL_PATH)
options = HandLandmarkerOptions(
    base_options=base_options,
    running_mode=RunningMode.IMAGE,
    num_hands=1
)
landmarker = HandLandmarker.create_from_options(options)

def generar_etiquetas_en(subset):
    img_dir = os.path.join(DATA_DIR, subset)
    lbl_dir = os.path.join(LABEL_DIR, subset)

    for filename in os.listdir(img_dir):
        if not filename.lower().endswith(('.jpg', '.jpeg', '.png')):
            continue

        img_path = os.path.join(img_dir, filename)
        image = cv2.imread(img_path)
        if image is None:
            print(f"⚠️ Error loading image: {img_path}")
            continue
            
        # Convert to RGB and create MediaPipe Image
        rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_image)
        
        # Detect hand landmarks
        result = landmarker.detect(mp_image)
        h, w = image.shape[:2]

        label_path = os.path.join(lbl_dir, os.path.splitext(filename)[0] + ".txt")
        with open(label_path, "w") as f:
            if result.hand_landmarks:
                for hand_landmarks in result.hand_landmarks:
                    # Extract coordinates and convert to pixel values
                    x_coords = [landmark.x * w for landmark in hand_landmarks]
                    y_coords = [landmark.y * h for landmark in hand_landmarks]
                    
                    # Calculate bounding box
                    xmin = max(min(x_coords), 0)
                    xmax = min(max(x_coords), w)
                    ymin = max(min(y_coords), 0)
                    ymax = min(max(y_coords), h)
                    
                    # Convert to YOLO format (normalized center coordinates and size)
                    x_center = ((xmin + xmax) / 2) / w
                    y_center = ((ymin + ymax) / 2) / h
                    width = (xmax - xmin) / w
                    height = (ymax - ymin) / h
                    
                    f.write(f"0 {x_center:.6f} {y_center:.6f} {width:.6f} {height:.6f}\n")
            # If no hands detected, leave file empty (negative sample)
        print(f"Generated label for {filename}")

    print(f"Finished processing {subset} set")

# Process all subsets
for subset in SUBSETS:
    print(f"🔍 Processing {subset} images...")
    generar_etiquetas_en(subset)

print("🎉 All labels generated successfully!")