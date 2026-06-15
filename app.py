from flask import Flask, render_template, request
from ultralytics import YOLO
import os
import shutil

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
RESULT_FOLDER = "static/results"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)

model = YOLO("runs/detect/train/weights/best.pt")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    file = request.files["image"]

    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    results = model.predict(
        source=filepath,
        save=True,
        conf=0.25
    )

    disease = "Healthy"

    if len(results[0].boxes.cls) > 0:
        class_id = int(results[0].boxes.cls[0])
        disease = model.names[class_id]

    latest_predict = sorted(
        os.listdir("runs/detect"),
        key=lambda x: os.path.getmtime(
            os.path.join("runs/detect", x)
        )
    )[-1]

    result_img = os.path.join(
        "runs/detect",
        latest_predict,
        os.path.basename(filepath)
    )

    final_img = os.path.join(
        RESULT_FOLDER,
        os.path.basename(filepath)
    )

    shutil.copy(result_img, final_img)

    return render_template(
        "index.html",
        disease=disease,
        image=final_img
    )

if __name__ == "__main__":
    app.run(debug=True)