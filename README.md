# 🌿 Plant Disease Classification with TensorFlow

A **Deep Learning Computer Vision project** that detects **plant diseases from leaf images** using **TensorFlow and Convolutional Neural Networks (CNN)**.

This project follows a **professional Machine Learning project structure**, making it suitable for **AI / ML portfolios** and research experiments.

---

# 📌 Project Overview

Plant diseases significantly affect crop production worldwide.
This project builds an **AI model capable of identifying plant diseases from images of leaves**.

The model learns patterns from thousands of plant leaf images and predicts the **type of disease or whether the plant is healthy**.

Example workflow:

Leaf Image
↓
Image Preprocessing
↓
CNN Model Prediction
↓
Disease Classification

---

# 🧠 Model Architecture

The model uses a **Convolutional Neural Network (CNN)** built with **TensorFlow/Keras**.

Key components:

* Image normalization
* Convolutional layers
* Max pooling layers
* Fully connected layers
* Softmax classification

Example architecture:

```text
Input Image (224x224)
      ↓
Rescaling Layer
      ↓
Conv2D + MaxPooling
      ↓
Conv2D + MaxPooling
      ↓
Conv2D + MaxPooling
      ↓
Flatten
      ↓
Dense Layer
      ↓
Softmax Output
```

---

# 📊 Dataset

This project uses the popular **PlantVillage dataset** available on Kaggle.

Dataset contains:

* 50,000+ plant leaf images
* Multiple plant species
* Multiple disease categories

Example classes:

* Apple Scab
* Apple Black Rot
* Potato Late Blight
* Tomato Early Blight
* Healthy Leaves

The dataset is downloaded automatically using **kagglehub**.

---

# 📂 Project Structure

```
plant-disease-ai
│
├── data
│   ├── raw
│   └── processed
│
├── models
│
├── src
│   ├── data
│   │   └── download_dataset.py
│   │
│   ├── features
│   │   └── prepare_dataset.py
│   │
│   ├── models
│   │   ├── train_model.py
│   │   └── predict.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

### Folder Explanation

| Folder         | Description                   |
| -------------- | ----------------------------- |
| data/raw       | Original dataset from Kaggle  |
| data/processed | Processed dataset             |
| src/data       | Dataset download script       |
| src/features   | Dataset preprocessing         |
| src/models     | Model training and prediction |
| models         | Saved trained model           |

---

# ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/plant-disease-ai.git
cd plant-disease-ai
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# 📦 Requirements

Contents of **requirements.txt**

```
tensorflow
pandas
numpy
matplotlib
scikit-learn
opencv-python
kagglehub
```

---

# 🚀 Running the Project

Run the pipeline in the following order.

---

## 1️⃣ Download Dataset

```
python src/data/download_dataset.py
```

The dataset will be saved to:

```
data/raw
```

---

## 2️⃣ Prepare Dataset

```
python src/features/prepare_dataset.py
```

This step:

* Loads image dataset
* Splits training and validation data
* Resizes images to 224x224

---

## 3️⃣ Train Model

```
python src/models/train_model.py
```

Training process includes:

* CNN training
* Validation evaluation
* Model saving

Output model:

```
models/plant_disease_model.h5
```

---

## 4️⃣ Run Prediction

```
python src/models/predict.py
```

Example input:

```
Image path: leaf.jpg
```

Example output:

```
Prediction: Tomato Early Blight
Confidence: 0.96
```

---

# 🧪 Example Prediction

Input:

```
leaf_image.jpg
```

Output:

```
Predicted Class: Apple Scab
Confidence: 94%
```

---

# 📈 Model Training Output

During training you will see logs such as:

```
Epoch 1/10
accuracy: 0.81
val_accuracy: 0.78
```

Final accuracy typically reaches **85% – 95%** depending on training configuration.

---

# 🧾 .gitignore

Large files are ignored to keep the repository lightweight.

```
data/
models/
__pycache__/
*.pyc
```

Datasets and trained models will **not be pushed to GitHub**.

---

# 🔬 Future Improvements

Possible upgrades:

### 1️⃣ Transfer Learning

Use pretrained models:

* MobileNetV2
* EfficientNet
* ResNet50

These models significantly improve accuracy.

---

### 2️⃣ Web Application

Create a web interface where users upload leaf images.

Possible tools:

* Streamlit
* FastAPI
* Flask

---

### 3️⃣ Mobile AI

Convert model to **TensorFlow Lite** to run on mobile devices.

---

### 4️⃣ Real-Time Detection

Use webcam detection with **OpenCV**.

---

# 🎯 Learning Objectives

This project demonstrates:

* Computer Vision with TensorFlow
* Image classification with CNN
* Machine Learning project structuring
* Automated dataset pipelines
* Model training and evaluation

---

# ⭐ Portfolio Value

This project is suitable for portfolios in:

* Machine Learning Engineer
* AI Engineer
* Computer Vision Engineer
* Data Scientist

---

# 📜 License

This project is released under the **MIT License**.

---

# ❤️ Support

If you like this project:

⭐ Star the repository
🍴 Fork the project
📢 Share it with others
