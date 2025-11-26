from fastapi import FastAPI, WebSocket, WebSocketDisconnect, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from src.app.model import predict_frame
import base64
import cv2
import numpy as np

app = FastAPI()

# -----------------------------
# 🌐 Configuración CORS
# -----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
# 📁 Servir frontend estático
# -----------------------------
app.mount("/static", StaticFiles(directory="C:/Users/Nanon/Desktop/TrabajoGrado/App/lsc_translator-main/src/static"), name="static")

@app.get("/")
def serve_index():
    return FileResponse("C:/Users/Nanon/Desktop/TrabajoGrado/App/lsc_translator-main/src/static/index.html", media_type="text/html")


# -----------------------------
# 📡 WebSocket: envío de frames y predicciones
# -----------------------------
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    print("✅ Cliente conectado al WebSocket.")

    try:
        while True:
            # Recibe un frame codificado en base64 desde el cliente
            data = await websocket.receive_text()
            frame_bytes = base64.b64decode(data)
            
            # Convierte los bytes en imagen OpenCV
            np_arr = np.frombuffer(frame_bytes, np.uint8)
            frame = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

            # 🔍 Pasa el frame a tu modelo
            detections = predict_frame(frame)

            # Envía el resultado como JSON
            await websocket.send_json({"resultado": detections})

    except WebSocketDisconnect:
        print("❌ Cliente desconectado del WebSocket.")
    except Exception as e:
        print(f"⚠️ Error en WebSocket: {e}")
        await websocket.close()

