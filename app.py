import streamlit as st
import numpy as np
import json
from PIL import Image
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from src.calorie_estimator import estimate_calories

# -----------------------------------
# Load model
# -----------------------------------
MODEL_PATH = "models/food_classifier.h5"
CLASS_NAMES_PATH = "models/class_names.json"

model = load_model(MODEL_PATH)

with open(CLASS_NAMES_PATH, "r") as f:
    class_indices = json.load(f)

# index → class name mapping
class_names = {v: k for k, v in class_indices.items()}

# -----------------------------------
# Image preprocessing
# -----------------------------------
def preprocess_image(img):
    img = img.resize((224, 224))
    img_array = image.img_to_array(img)
    img_array = img_array / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    return img_array

# -----------------------------------
# Prediction
# -----------------------------------
def predict_food(img):
    img_array = preprocess_image(img)
    preds = model.predict(img_array)
    class_id = np.argmax(preds)
    confidence = float(np.max(preds)) * 100
    food_name = class_names[class_id]
    return food_name, confidence

# -----------------------------------
# Streamlit UI
# -----------------------------------
st.set_page_config(page_title="Indian Food Calorie Estimator")

st.title("🍽️ Indian Food Recognition & Calorie Estimator")
st.write("Upload an image of Indian food to identify it and estimate calories.")

uploaded_file = st.file_uploader("Upload food image", type=["jpg", "jpeg", "png"])

if uploaded_file:
    img = Image.open(uploaded_file)
    st.image(img, caption="Uploaded Image", use_column_width=True)

    if st.button("Predict"):
        with st.spinner("Analyzing image..."):
            food, confidence = predict_food(img)
            calories = estimate_calories(food)

        st.success("Prediction Complete")
        st.write(f"### 🍛 Food Item: **{food.replace('_',' ').title()}**")
        st.write(f"### 🎯 Confidence: **{confidence:.2f}%**")
        st.write(f"### 🔥 Estimated Calories: **{calories} kcal / serving**")
