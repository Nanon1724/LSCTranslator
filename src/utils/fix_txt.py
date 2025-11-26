import os

DATA_DIR = "data"
LABEL_DIR = "labels"
SUBSETS = ["train", "val"]

# lista de clases
label_map = {
    '1': 0, '10': 1, '4': 2, '5': 3, '6': 4, '7': 5, '8': 6, '9': 7,
    'A': 8, 'ANNOS': 9, 'B': 10, 'BUENAS': 11, 'BUENOS':11, 'C': 12, 'D': 13, 'DIAS': 14,
    'E': 15, 'F': 16, 'G': 17, 'GUSTAR': 18, 'H': 19, 'HOLA': 20, 'I': 21,
    'J': 22, 'K': 23, 'L': 24, 'LICOR': 25, 'M': 26, 'MIL': 27, 'MILLON': 28,
    'N': 29, 'NN': 30, 'NOCHES': 31, 'NOMBRE': 32, 'O': 33, 'P': 34, 'Q': 35,
    'R': 36, 'S': 37, 'T': 38, 'TARDES': 39, 'U': 40, 'V': 41, 'W': 42,
    'X': 43, 'Y': 44, 'YO': 45, 'Z': 46
}

def actualizar_labels_en(subset):
    img_dir = os.path.join(DATA_DIR, subset)
    lbl_dir = os.path.join(LABEL_DIR, subset)

    for file in os.listdir(lbl_dir):
        if not file.endswith(".txt"):
            continue

        name_txt = os.path.splitext(file)[0]
        # Buscar la imagen correspondiente para extraer la clase (basado en nombre)
        posibles = [f for f in os.listdir(img_dir) if name_txt in f]
        if not posibles:
            print(f"Imagen no encontrada para {file}")
            continue

        nombre_imagen = posibles[0]
        partes = nombre_imagen.split("_")
        if len(partes) < 3:
            print(f"Nombre no reconocido: {nombre_imagen}")
            continue

        clase = partes[2].upper()  # Por ejemplo: HOLA

        if clase not in label_map:
            print(f"Clase desconocida '{clase}' en {nombre_imagen}")
            continue

        clase_id = label_map[clase]

        label_path = os.path.join(lbl_dir, file)
        with open(label_path, "r") as f:
            lines = f.readlines()

        with open(label_path, "w") as f:
            for line in lines:
                if line.strip() == "":
                    continue
                parts = line.strip().split()
                parts[0] = str(clase_id)  # Reemplazar la clase
                f.write(" ".join(parts) + "\n")

        print(f"Actualizado {file} a clase {clase_id} ({clase})")

# Procesar ambos subconjuntos
for subset in SUBSETS:
    actualizar_labels_en(subset)

print("Todos los archivos de etiquetas han sido actualizados.")
