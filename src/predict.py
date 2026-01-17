import json
import numpy as np
from PIL import Image
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

MODEL_PATH = "models/food_classifier.h5"
CLASS_NAMES_PATH = "models/class_names.json"

# Load model
model = load_model(MODEL_PATH)

# Load class names
with open(CLASS_NAMES_PATH, "r") as f:
    class_indices = json.load(f)

class_names = list(class_indices.keys())

def preprocess_image(img):
    img = img.resize((224, 224))
    img_array = image.img_to_array(img)
    img_array = img_array / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    return img_array

def predict_food(img):
    processed_img = preprocess_image(img)
    predictions = model.predict(processed_img)
    
    class_id = np.argmax(predictions)
    confidence = float(np.max(predictions)) * 100
    food_name = class_names[class_id]

    return food_name, confidence
