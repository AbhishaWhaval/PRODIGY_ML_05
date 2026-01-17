import json
from data_loader import load_data
from model import build_model

DATA_DIR = "dataset/Indian Food Images"
MODEL_PATH = "models/food_classifier.h5"
CLASS_NAMES_PATH = "models/class_names.json"
EPOCHS = 10

def train():
    train_gen, val_gen = load_data(DATA_DIR)
    
    model = build_model(num_classes=train_gen.num_classes)

    model.fit(
        train_gen,
        validation_data=val_gen,
        epochs=EPOCHS
    )

    # Save model
    model.save(MODEL_PATH)

    # Save class names
    with open(CLASS_NAMES_PATH, "w") as f:
        json.dump(train_gen.class_indices, f)

    print("✅ Model training completed and saved.")

if __name__ == "__main__":
    train()
