const video = document.getElementById("video");
const startBtn = document.getElementById("startBtn");
const placeholder = document.getElementById("placeholder");
const translationBox = document.getElementById("translation");

let ws;
let streaming = false;

startBtn.addEventListener("click", async () => {
  if (!streaming) {
    await startVideo();
    startWebSocket();
    startBtn.textContent = "Detener Reconocimiento";
    streaming = true;
  } else {
    ws?.close();
    stopVideo();
    startBtn.textContent = "Iniciar Reconocimiento";
    streaming = false;
  }
});

async function startVideo() {
  const stream = await navigator.mediaDevices.getUserMedia({ video: true });
  video.srcObject = stream;
  video.classList.remove("hidden");
  placeholder.classList.add("hidden");
}

function stopVideo() {
  const stream = video.srcObject;
  if (stream) stream.getTracks().forEach((t) => t.stop());
  video.srcObject = null;
  video.classList.add("hidden");
  placeholder.classList.remove("hidden");
}

function startWebSocket() {
  ws = new WebSocket("ws://127.0.0.1:8000/ws");

  let lastChar = "";
  let sentence = "";

  ws.onmessage = (event) => {
    const data = JSON.parse(event.data);
    const detected = data.resultado?.trim();

    if (!detected) return;

    // Evita repetir el mismo carácter varias veces seguidas
    if (detected !== lastChar) {
      sentence += detected;
      translationBox.textContent = sentence;
      lastChar = detected;
    }
  };

  ws.onclose = () => console.log("Conexión WebSocket cerrada.");

  const canvas = document.createElement("canvas");
  const ctx = canvas.getContext("2d");

  setInterval(() => {
    if (!ws || ws.readyState !== WebSocket.OPEN) return;

    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;
    ctx.drawImage(video, 0, 0, canvas.width, canvas.height);

    canvas.toBlob((blob) => {
      const reader = new FileReader();
      reader.onloadend = () => {
        const base64 = reader.result.split(",")[1];
        ws.send(base64);
      };
      reader.readAsDataURL(blob);
    }, "image/jpeg");
  }, 300);
}

const clearBtn = document.getElementById("clearBtn");
clearBtn.addEventListener("click", () => {
  sentence = "";
  lastChar = "";
  translationBox.textContent = "Texto limpiado.";
});
