import os
import yaml

# Ruta base de tu dataset dividido
DATA_DIR = 'data'
TRAIN_DIR = os.path.join(DATA_DIR, 'train')
VAL_DIR = os.path.join(DATA_DIR, 'val')
YAML_PATH = 'lsc.yaml'  # Archivo final que usará

def generar_yaml():
    clases = sorted(os.listdir(TRAIN_DIR))  # Se asume que cada subcarpeta es una clase

    yaml_dict = {
        'train': os.path.abspath(TRAIN_DIR),
        'val': os.path.abspath(VAL_DIR),
        'nc': len(clases),
        'names': clases
    }

    with open(YAML_PATH, 'w') as f:
        yaml.dump(yaml_dict, f, default_flow_style=False, allow_unicode=True)

    print(f"Archivo YAML creado: {YAML_PATH}")
    print(f"Clases detectadas ({len(clases)}): {clases}")

if __name__ == "__main__":
    generar_yaml()
