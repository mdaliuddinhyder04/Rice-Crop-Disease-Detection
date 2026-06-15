from ultralytics import YOLO

# Load trained model
model = YOLO("runs/detect/train/weights/best.pt")

# Predict on image/folder
results = model.predict(
    source="test.jpg",   # Change image path
    save=True,
    conf=0.25
)

print("Prediction Completed")