import os
import shutil

LSC70_ROOT = 'LSC70'
ORIGINS = ['LSC70AN', 'LSC70ANH', 'LSC70W']
DEST_BASE = 'data'
TRAIN_IMAGES = [0, 1, 2, 3]
VAL_IMAGES = [4, 5]
IMG_EXT = ['.jpg', '.jpeg', '.png']

def asegurar_dir(path):
    os.makedirs(path, exist_ok=True)

def procesar_dataset():
    for origen in ORIGINS:
        full_origen_path = os.path.join(LSC70_ROOT, origen)
        for persona in os.listdir(full_origen_path):
            persona_path = os.path.join(full_origen_path, persona)
            if not os.path.isdir(persona_path):
                continue
            for seña in os.listdir(persona_path):
                seña_path = os.path.join(persona_path, seña)
                if not os.path.isdir(seña_path):
                    continue

                for img_file in os.listdir(seña_path):
                    if not any(img_file.lower().endswith(ext) for ext in IMG_EXT):
                        continue
                    try:
                        num_img = int(img_file.split('_')[-1].split('.')[0])
                    except:
                        continue

                    subset = 'train' if num_img in TRAIN_IMAGES else 'val' if num_img in VAL_IMAGES else None
                    if subset is None:
                        continue

                    dst_img_dir = os.path.join(DEST_BASE, subset)
                    asegurar_dir(dst_img_dir)

                    src_img = os.path.join(seña_path, img_file)
                    new_name = f"{origen}_{img_file}"
                    dst_img = os.path.join(dst_img_dir, new_name)
                    shutil.copyfile(src_img, dst_img)

    print("Imágenes organizadas y copiadas a data/train y data/val.")

if __name__ == "__main__":
    procesar_dataset()
