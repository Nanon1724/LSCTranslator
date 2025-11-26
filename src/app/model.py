from ultralytics import YOLO
import cv2
import numpy as np
import torch

# Cargar modelo una sola vez
device = "cuda" if torch.cuda.is_available() else "cpu"
model = YOLO("C:/Users/Nanon/Desktop/TrabajoGrado/App/lsc_translator-main/runs/detect/train/weights/best.pt")

def predict_frame(frame):
    """Procesa un solo frame (OpenCV BGR) y devuelve el label detectado."""
    results = model.predict(frame, device=device, conf=0.3)
    for result in results:
        boxes = result.boxes
        if len(boxes) > 0:
            cls = int(boxes[0].cls[0])
            label = model.names[cls]
            return label
    return ""
