
import json
import numpy as np

from pathlib import Path
from functools import lru_cache
from PIL import Image
from django.conf import settings
from tensorflow.keras.models import load_model


MODEL_PATH = (
    Path(settings.BASE_DIR)
    / "ml_model"
    / "tomato_disease_model.keras"
)

CLASS_PATH = (
    Path(settings.BASE_DIR)
    / "ml_model"
    / "class_names.json"
)


@lru_cache(maxsize=1)
def get_model():
    return load_model(MODEL_PATH)


@lru_cache(maxsize=1)
def get_class_names():
    with open(CLASS_PATH, "r") as file:
        return json.load(file)


def predict_disease(image_path):

    model = get_model()
    class_names = get_class_names()

    # Load uploaded image
    image = Image.open(image_path).convert("RGB")

    # Resize image
    image = image.resize((224, 224))

    # Convert to NumPy array
    image_array = np.array(image, dtype=np.float32)

    # Normalize image
    image_array = image_array / 255.0

    # Add batch dimension
    image_array = np.expand_dims(image_array, axis=0)

    # Predict using CNN
    predictions = model.predict(image_array, verbose=0)

    # Get predicted class
    predicted_index = int(np.argmax(predictions[0]))

    # Get confidence
    confidence = float(
        predictions[0][predicted_index] * 100
    )

    disease_name = class_names[str(predicted_index)]

    return {
        "disease": disease_name,
        "confidence": confidence
    }
