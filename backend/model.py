import io
from PIL import Image
import numpy as np
import tensorflow as tf

def load_model():
    print("Loading trained model...")
    model = tf.keras.models.load_model("plant_disease_model.h5")
    print("Model loaded successfully.")
    return model

def predict_disease(model, image_bytes):
    image = Image.open(io.BytesIO(image_bytes)).resize((224,224)).convert("RGB")
    img_array = np.array(image) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    preds = model.predict(img_array)
    class_idx = preds.argmax()
    confidence = preds[0][class_idx]

    # Update with your real dataset class names
    class_names = {
        0: "Fungal Infection",
        1: "Pest Infestation",
        2: "Healthy Plant"
    }
    remedies = {
        0: "Apply appropriate fungicide to treat the infection.",
        1: "Spray recommended pesticide to control pests.",
        2: "The plant is healthy. Maintain good practices."
    }

    diagnosis = class_names.get(class_idx, "Unknown condition")
    remedy = remedies.get(class_idx, "No remedy available")

    return diagnosis, float(confidence), remedy
