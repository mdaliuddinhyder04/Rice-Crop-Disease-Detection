# 🌾 Rice Crop Disease Detection using YOLOv8

<p align="center">
  <b>AI-Powered Rice Leaf Disease Detection System</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue">
  <img src="https://img.shields.io/badge/Flask-Web%20Application-green">
  <img src="https://img.shields.io/badge/YOLOv8-Object%20Detection-orange">
  <img src="https://img.shields.io/badge/OpenCV-Computer%20Vision-red">
  <img src="https://img.shields.io/badge/Deep%20Learning-PyTorch-purple">
</p>

---

# 📖 Overview

Rice Crop Disease Detection is a Deep Learning-based web application that identifies diseases in rice leaves using the YOLOv8 object detection model. The system allows farmers, agricultural researchers, and students to upload images of rice leaves and instantly receive disease detection results with annotated images.

The project combines Computer Vision, Deep Learning, and Flask Web Development to provide a simple and effective disease diagnosis tool for precision agriculture.

---

# 🎯 Problem Statement

Rice crops are vulnerable to various diseases that can significantly reduce yield and quality. Manual disease identification requires expertise and may be time-consuming.

This project aims to:

- Detect rice leaf diseases automatically
- Reduce dependency on manual inspection
- Provide quick disease diagnosis
- Assist farmers in early disease management
- Improve agricultural productivity through AI

---

# ✨ Features

### 🌿 Disease Detection
- Upload rice leaf images
- Automatic disease identification
- Real-time prediction using YOLOv8
- Supports healthy and diseased leaf detection

### 🧠 Deep Learning Model
- YOLOv8 Nano architecture
- Object detection-based disease classification
- Trained on rice leaf disease datasets
- High-speed inference

### 🌐 Web Application
- User-friendly Flask interface
- Instant prediction results
- Annotated image visualization
- Easy image upload system

### 📊 Result Visualization
- Bounding box detection
- Disease class prediction
- Processed image display
- Confidence-based detection

---

# 🏗️ System Architecture

```text
Rice Leaf Image
        │
        ▼
Image Upload
        │
        ▼
Flask Application
        │
        ▼
YOLOv8 Model
        │
        ▼
Disease Detection
        │
        ▼
Annotated Result Image
        │
        ▼
Prediction Output
```

---

# 🛠️ Tech Stack

## Programming Language
- Python

## Deep Learning
- YOLOv8
- PyTorch
- Ultralytics

## Web Framework
- Flask

## Computer Vision
- OpenCV
- Pillow

## Dataset Source
- Kaggle Rice Leaf Disease Dataset

---

# 📂 Project Structure

```text
Rice Crop Disease Detection/
│
├── app.py
├── train.py
├── predict.py
├── requirements.txt
│
├── templates/
│   └── index.html
│
├── uploads/
│
├── static/
│   └── results/
│
└── runs/
    └── detect/
        └── train/
            └── weights/
                └── best.pt
```

---

# ⚙️ Working Process

### Step 1: Upload Image
User uploads a rice leaf image through the web interface.

### Step 2: Image Processing
The image is stored temporarily in the uploads folder.

### Step 3: Disease Detection
YOLOv8 performs object detection and classification on the uploaded image.

### Step 4: Result Generation
Detected disease regions are highlighted using bounding boxes.

### Step 5: Display Output
The processed image and disease name are displayed on the webpage.

---

# 🚀 Installation

## Clone Repository

```bash
git clone <repository-url>

cd Rice-Crop-Disease-Detection
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows

```bash
venv\Scripts\activate
```

Linux/macOS

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Train the Model

```bash
python train.py
```

The script:

- Downloads the rice disease dataset from Kaggle
- Loads YOLOv8 Nano model
- Trains the model
- Saves trained weights

---

## Run Application

```bash
python app.py
```

---

# 🌐 Access Application

Open browser:

```text
http://127.0.0.1:5000
```

---

# 🔍 Standalone Prediction

To test prediction directly:

```bash
python predict.py
```

The model will:

- Load trained weights
- Predict disease class
- Save detection results

---

# 📊 Model Details

### Model Architecture

- YOLOv8 Nano (YOLOv8n)
- Real-Time Object Detection
- Lightweight and Fast Inference

### Training Configuration

| Parameter | Value |
|------------|--------|
| Model | YOLOv8n |
| Epochs | 10 |
| Image Size | 320 |
| Batch Size | 8 |
| Device | CPU |

---

# 🌾 Applications

- Smart Agriculture
- Crop Health Monitoring
- Precision Farming
- Agricultural Research
- Disease Surveillance
- Farmer Assistance Systems

---

# 📈 Future Enhancements

- Mobile Application
- Multi-Crop Disease Detection
- Real-Time Camera Detection
- Disease Severity Estimation
- Treatment Recommendation System
- Cloud Deployment
- IoT-Based Smart Farming Integration
- Farmer Alert System

---

# 🎓 Learning Outcomes

This project demonstrates:

- Deep Learning for Agriculture
- Object Detection using YOLOv8
- Computer Vision Applications
- Flask Web Development
- Dataset Handling
- Model Training and Deployment
- AI-Powered Agricultural Solutions

---

# 👨‍💻 Author

**Mohammed Aliuddin Hyder**

📧 mohammedaliuddinhyder04@gmail.com

🔗 LinkedIn: www.linkedin.com/in/mdaliuddinhyder04

🔗 GitHub: https://github.com/mdaliuddinhyder04

---

# ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.

Your support helps improve future AI, Machine Learning, and Agricultural Technology projects.
