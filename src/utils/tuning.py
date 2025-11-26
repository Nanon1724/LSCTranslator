import optuna
from ultralytics import YOLO

DATA_PATH = "C:/Users/Nanon/Desktop/TrabajoGrado/App/lsc_translator-main/lsc.yaml"

def objective(trial):
    # Rango de valores a probar
    lr0 = trial.suggest_float("lr0", 1e-4, 1e-1, log=True)
    momentum = trial.suggest_float("momentum", 0.8, 0.98)
    weight_decay = trial.suggest_float("weight_decay", 0.0001, 0.01, log=True)
    warmup_epochs = trial.suggest_int("warmup_epochs", 0, 5)

    # Entrenar modelo con los hiperparámetros actuales
    model = YOLO("yolov8n.pt")
    results = model.train(
        data=DATA_PATH,
        epochs=30,
        imgsz=640,
        lr0=lr0,
        momentum=momentum,
        weight_decay=weight_decay,
        warmup_epochs=warmup_epochs,
        device=0,
        verbose=False
    )

    # Retornar métrica a optimizar
    return results.results_dict["metrics/mAP50-95(B)"]

# Crear y ejecutar el estudio
study = optuna.create_study(direction="maximize")
study.optimize(objective, n_trials=20)

print("Mejor conjunto de hiperparámetros encontrados:")
print(study.best_params)
