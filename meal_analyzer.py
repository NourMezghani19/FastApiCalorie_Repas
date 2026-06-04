import tensorflow as tf
import numpy as np
import json
from PIL import Image
import io

model = None
class_names = []

def load_model():
    global model, class_names

    with open("models/class_names.json", "r") as f:
        class_names = json.load(f)

    # Reconstruction exacte de l'architecture (lue depuis l'erreur)
    base = tf.keras.applications.MobileNetV2(
        input_shape=(224, 224, 3),
        include_top=False,
        weights="imagenet"
    )
    base.trainable = False

    model = tf.keras.Sequential([
        tf.keras.Input(shape=(224, 224, 3)),
        tf.keras.layers.Rescaling(1./255),
        base,
        tf.keras.layers.GlobalAveragePooling2D(),
        tf.keras.layers.Dense(256, activation="relu"),
        tf.keras.layers.Dropout(0.3),
        tf.keras.layers.Dense(len(class_names), activation="softmax"),
    ])

    # Charger les poids seulement (pas la config)
    model.load_weights("models/food101_weights.weights.h5")
    print(f"✓ Modèle chargé — {len(class_names)} classes")


def analyser_repas(image_bytes):
    img = Image.open(io.BytesIO(image_bytes)).resize((224, 224)).convert("RGB")
    img_array = np.array(img, dtype=np.float32)
    img_array = np.expand_dims(img_array, axis=0)
    # ⚠️ pas de /255 ici — la couche Rescaling s'en charge

    predictions = model.predict(img_array, verbose=0)
    top_idx = int(np.argmax(predictions[0]))
    confiance = float(predictions[0][top_idx])
    plat = class_names[top_idx].replace("_", " ").title()

    return {
        "plat": plat,
        "confiance": round(confiance * 100, 2),
        "top3": [
            {
                "plat": class_names[i].replace("_", " ").title(),
                "confiance": round(float(predictions[0][i]) * 100, 2)
            }
            for i in np.argsort(predictions[0])[-3:][::-1]
        ]
    }