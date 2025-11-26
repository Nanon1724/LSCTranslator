from ultralytics import YOLO
import cv2

# Cargar modelo (usa CPU si tu GPU da error)
model = YOLO("C:/Users/Nanon/Desktop/TrabajoGrado/App/lsc_translator-main/runs/detect/train/weights/best.pt")
device = "cuda"
print(f"Usando dispositivo: {device}")

# Iniciar cámara
cap = cv2.VideoCapture(0)

# Fuente para mostrar el texto
font = cv2.FONT_HERSHEY_SIMPLEX
text_color = (0, 255, 0)
font_scale = 2
thickness = 3

last_label = ""
frame_count = 0
frames_to_show = 15  # Cuántos frames mantener el texto visible

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Detección
    results = model.predict(frame, device=device, conf=0.3)
    detected_label = None

    for result in results:
        boxes = result.boxes
        for box in boxes:
            cls = int(box.cls[0])
            label = model.names[cls]
            detected_label = label

            # Dibujar caja
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 255), 2)
            cv2.putText(frame, label, (x1, y1 - 10), font, 0.8, (255, 255, 255), 2)

    # Mostrar texto grande arriba
    if detected_label:
        last_label = detected_label
        frame_count = frames_to_show
    elif frame_count > 0:
        frame_count -= 1

    if frame_count > 0 and last_label:
        cv2.putText(frame, f"{last_label}", (50, 100), font, font_scale, text_color, thickness, cv2.LINE_AA)

    cv2.imshow("Traductor LSC en tiempo real", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
