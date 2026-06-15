from ultralytics import YOLO
import kagglehub
import os

# Download dataset
dataset_path = kagglehub.dataset_download(
    "yusufmurtaza01/rice-leaf-diseases"
)

print("Dataset Path:", dataset_path)

# Path to data.yaml
data_yaml = os.path.join(dataset_path, "data.yaml")

# Load YOLOv8 Nano model
model = YOLO("yolov8n.pt")

# Train model
model.train(
    data=data_yaml,
    epochs=10,
    imgsz=320,
    batch=8,
    device="cpu"
)

print("Training Completed")