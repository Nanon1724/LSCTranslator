const micBtn = document.getElementById("micBtn");
const voiceText = document.getElementById("voiceText");

let recognition;
let listening = false;

if ("webkitSpeechRecognition" in window) {
  recognition = new webkitSpeechRecognition();
  recognition.lang = "es-CO"; // idioma español colombiano
  recognition.continuous = true; // escucha continua
  recognition.interimResults = true; // muestra texto parcial

  recognition.onstart = () => {
    micBtn.classList.remove("bg-purple-600", "hover:bg-purple-700");
    micBtn.classList.add("bg-red-600", "hover:bg-red-700", "animate-pulse");
    voiceText.textContent = "🎙️ Escuchando...";
  };

  recognition.onresult = (event) => {
    let finalText = "";
    let interimText = "";

    for (let i = event.resultIndex; i < event.results.length; i++) {
      const transcript = event.results[i][0].transcript;
      if (event.results[i].isFinal) {
        finalText += transcript + " ";
      } else {
        interimText += transcript;
      }
    }

    voiceText.innerHTML = `
      <span class="text-gray-800">${finalText}</span>
      <span class="text-gray-400">${interimText}</span>
    `;
  };

  recognition.onerror = (event) => {
    console.error("Error de reconocimiento:", event.error);
    micBtn.classList.remove("bg-purple-800");
    listening = false;

    if (event.error === "not-allowed") {
      voiceText.textContent = "❌ Permiso de micrófono denegado.";
    } else {
      voiceText.textContent = "⚠️ Error en el reconocimiento.";
    }
  };

  recognition.onend = () => {
    micBtn.classList.remove("bg-red-600", "hover:bg-red-700", "animate-pulse");
    micBtn.classList.add("bg-purple-600", "hover:bg-purple-700");
    listening = false;
  };
} else {
  voiceText.textContent =
    "❌ Tu navegador no soporta reconocimiento de voz (usa Chrome).";
}

micBtn.addEventListener("click", () => {
  if (!recognition) return;

  if (!listening) {
    try {
      recognition.start();
      listening = true;
    } catch (e) {
      console.warn("Reconocimiento ya activo.");
    }
  } else {
    recognition.stop();
    listening = false;
  }
});
