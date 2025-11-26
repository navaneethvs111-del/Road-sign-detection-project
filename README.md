# 🚦 Smart Traffic Sign Recognition Project

This project implements a **Smart Traffic Sign Recognition System** using a **Convolutional Neural Network (CNN)** for accurate classification and a **Streamlit app** for a user-friendly, real-time prediction interface. Detecting traffic signs in real-time is crucial for **autonomous driving systems**.  

---

## 📝 Project Overview

The project leverages deep learning to automatically learn image features and efficiently classify traffic signs.  

### 🌟 Key Features

- **📂 Dataset Preparation:** Organized traffic sign images into **Train, Validation, and Test sets**.  
- **🧠 Model Development:** Built and trained a **CNN** model for traffic sign classification.  
- **🎨 Data Augmentation:** Applied **RandomFlip**, **RandomRotation**, and **RandomZoom** to improve model generalization.  
- **📊 Model Evaluation:** Measured performance on the **test set** to check accuracy.  
- **🔮 Prediction Function:** Generated predictions with **confidence scores**.  
- **💻 Streamlit App:** Developed a **user-friendly interface** for real-time predictions.  

> Developed by **Ajay Palanisamy** in **March (DA & DS)**.

---

## 🏗 Model Architecture

The CNN model is built sequentially with the following layers:

- **Rescaling Layer:** Normalizes image pixel values.  
- **Convolutional & MaxPooling Layers:** Three pairs to extract image features.  
- **Flatten Layer:** Converts features to a 1D vector.  
- **Dropout Layer (0.2):** Reduces overfitting.  
- **Dense Layers:** Hidden layer with 128 neurons and output layer for traffic sign classes.  

### ⚙️ Training Details

- **Epochs:** 15  
- **Optimizer:** Adam  
- **Loss Function:** SparseCategoricalCrossentropy  
- **Metrics:** Accuracy  

**Test Accuracy:** 53.68%  

---

## 🔧 Hyperparameter Tuning

Hyperparameter tuning was performed using **RandomSearch** to maximize validation accuracy.

**Best Hyperparameters Found:**  

| Parameter       | Value       |
|-----------------|------------|
| Filters         | 32, 96, 192 |
| Kernel Size     | 5, 3       |
| Dropout Rate    | 0.4        |
| Dense Units     | 256        |
| Learning Rate   | 0.001      |
| Epochs          | 30 (with early stopping) |

**Insight:** The tuned model achieved **14% Test Accuracy**, indicating a need for more data or further optimization.  

---

## 🌐 Streamlit Application

The **Road Sign Prediction App** allows users to:

- Select any road sign image from the **TEST folder**.  
- Automatically detect the **class ID** from the folder name.  
- Display the **class name** and optional **confidence score** using the trained model.  

---

## 🚀 Future Enhancements

- Further **model tuning** to improve accuracy.  
- **Multilingual voice predictions** for traffic signs.  
- **Real-time video detection** for autonomous vehicles.  

---

### 🔗 Technologies Used

- **Python**  
- **TensorFlow/Keras**  
- **Streamlit**  
- **OpenCV (optional for image preprocessing)**
