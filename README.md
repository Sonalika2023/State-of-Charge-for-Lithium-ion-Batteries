
# 🔋 State-of-Charge (SoC) Prediction for Lithium-Ion Batteries

## 📌 Project Overview
This project focuses on **accurate estimation of the State-of-Charge (SoC)** of lithium-ion batteries using **deep learning models with attention mechanisms**. Reliable SoC estimation is critical for applications in **electric vehicles (EVs)**, renewable energy storage, and portable electronics, where efficiency, safety, and longevity of batteries are essential.

We integrate **NASA Ames Prognostics Center of Excellence** and **CALCE Samsung INR18650-20R** datasets to train advanced sequence models for predicting SoC from discharge cycle data.

---

## 🚀 Features
- Preprocessing and integration of large-scale NASA and CALCE battery datasets  
- Sequence modeling using **Stacked LSTM with Attention**  
- Comparative experiments with **BiGRU + Attention**, **CNN-BiGRU + Attention**, and **CNN-BiLSTM + Attention**  
- Model evaluation using **MAE, RMSE, R², and custom accuracy metric (±0.1 SoC units)**  
- Integration of **Explainable AI (XAI)** using **LIME** and **SHAP** for interpretability  

---

## 🗂 Dataset
- **NASA Ames Prognostics Center of Excellence dataset**
- **CALCE Samsung INR18650-20R dataset**
- Combined dataset: **210,851 rows** with **8 features** (including cycle index, discharge capacity, internal resistance, etc.)

---

## 🧠 Methodology
1. **Data Preprocessing**  
   - Cleaned and merged datasets  
   - Normalized features with `StandardScaler`  
   - Generated time-series sequences for model input  

2. **Model Architectures**  
   - **Stacked LSTM + Attention (Best Performing)**  
   - **BiGRU + Attention**  
   - **CNN-BiGRU + Attention**  
   - **CNN-BiLSTM + Attention**

3. **Evaluation Metrics**  
   - Mean Absolute Error (MAE)  
   - Root Mean Squared Error (RMSE)  
   - Coefficient of Determination (R²)  
   - Custom accuracy within ±0.1 SoC units  

---

## 📊 Results
- **Best Model:** Stacked LSTM with Attention  
- **Performance:**  
  - MAE = **0.0021**  
  - RMSE = **0.0118**  
  - R² = **0.9948**  
  - Accuracy = **99.75%** (within ±0.1 SoC units)  

---

## 🧩 Explainability
To improve trust and transparency in predictions:
- **LIME**: Local feature importance analysis  
- **SHAP**: Global feature contribution visualization  

---

## ⚙️ Tech Stack
- **Languages**: Python  
- **Libraries**: PyTorch, NumPy, Pandas, Scikit-learn, Matplotlib, Seaborn  
- **Explainability**: LIME, SHAP  
- **Deployment**: Streamlit  

---

## 📌 Applications
- Electric Vehicle (EV) battery management systems  
- Renewable energy storage optimization  
- Smart grid systems  
- Portable electronic devices  

---

## 📖 Future Work
- Incorporate **real-time online learning** for adaptive SoC estimation  
- Extend to **State-of-Health (SoH)** prediction  
- Deploy optimized models for **edge devices**  

---

## 👤 Author
**Sonalika Donthula**  
Project on **State-of-Charge Prediction for Lithium-Ion Batteries using Deep Learning with Attention Mechanisms**  

---
