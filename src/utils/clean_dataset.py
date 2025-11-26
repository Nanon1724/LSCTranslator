import os

# Rutas de tus carpetas
paths = [
    "C:/Users/Nanon/Desktop/TrabajoGrado/App/lsc_translator-main/data/train",
    "C:/Users/Nanon/Desktop/TrabajoGrado/App/lsc_translator-main/data/val"
]


def revisar_dataset(path):
    print(f"\n📂 Revisando carpeta: {path}")
    total_txt = 0
    vacios = 0
    sin_imagen = 0
    invalidos = 0

    archivos_invalidos = []

    for file in os.listdir(path):
        if file.endswith(".txt"):
            total_txt += 1
            txt_path = os.path.join(path, file)
            img_path = txt_path.replace(".txt", ".jpg")

            # Verificar si la imagen correspondiente existe
            if not os.path.exists(img_path):
                sin_imagen += 1
                archivos_invalidos.append((txt_path, None, "Sin imagen"))
                continue

            # Leer contenido del .txt
            with open(txt_path, "r") as f:
                lines = [line.strip() for line in f.readlines() if line.strip()]

            if not lines:
                vacios += 1
                archivos_invalidos.append((txt_path, img_path, "Vacío"))
                continue

            # Validar formato YOLO: class cx cy w h (5 valores)
            for line in lines:
                parts = line.split()
                if len(parts) != 5:
                    invalidos += 1
                    archivos_invalidos.append((txt_path, img_path, f"Inválido ({len(parts)} valores)"))
                    break
                try:
                    cls = int(parts[0])
                    coords = list(map(float, parts[1:]))
                    if not all(0 <= x <= 1 for x in coords):
                        invalidos += 1
                        archivos_invalidos.append((txt_path, img_path, "Fuera de rango"))
                        break
                except ValueError:
                    invalidos += 1
                    archivos_invalidos.append((txt_path, img_path, "No numérico"))
                    break

    print(f"✅ Total archivos .txt: {total_txt}")
    print(f"⚠️ Vacíos: {vacios}")
    print(f"⚠️ Sin imagen asociada: {sin_imagen}")
    print(f"⚠️ Inválidos: {invalidos}")
    print(f"🧮 Total con problemas: {len(archivos_invalidos)}")

    if archivos_invalidos:
        print("\n🔎 Archivos problemáticos (primeros 30):")
        for txt, img, tipo in archivos_invalidos[:30]:
            print(f"  - {os.path.basename(txt)} [{tipo}]")

    print("-" * 60)
    return archivos_invalidos


def eliminar_archivos(archivos):
    """Elimina los archivos problemáticos (txt + imagen si existe)."""
    print("\n🗑️ Eliminando archivos problemáticos...\n")
    eliminados = 0
    for txt, img, _ in archivos:
        try:
            if os.path.exists(txt):
                os.remove(txt)
            if img and os.path.exists(img):
                os.remove(img)
            eliminados += 1
        except Exception as e:
            print(f"❌ Error eliminando {txt}: {e}")
    print(f"✅ Eliminados {eliminados} archivos (txt + jpg si existía).")


if __name__ == "__main__":
    print("🔍 Iniciando revisión del dataset LSC70...\n")
    total_invalidos = []
    for p in paths:
        total_invalidos.extend(revisar_dataset(p))

    print(f"\n📊 Revisión completada. Total archivos con problemas: {len(total_invalidos)}")

    if total_invalidos:
        opcion = input("\n¿Deseas eliminar los archivos con problemas? (s/n): ").strip().lower()
        if opcion == "s":
            eliminar_archivos(total_invalidos)
        else:
            print("🚫 No se eliminaron archivos.")
