# 🏦 Credit Card Fraud Detection using Machine Learning

## 📋 Description
This project implements machine learning algorithms to detect fraudulent credit card transactions. The system analyzes transaction patterns using various ML techniques and provides an interactive web interface for real-time fraud detection.

## ✨ Features
- **Machine Learning Models**: Multiple algorithms for fraud detection
- **Interactive Web App**: Streamlit-based interface for easy predictions
- **Data Preprocessing**: Complete pipeline for data cleaning and feature scaling
- **Model Evaluation**: Comprehensive metrics and performance analysis
- **Real-time Predictions**: Input transaction features and get instant fraud probability

## 🚀 Demo
The project includes a user-friendly web application built with Streamlit that allows users to:
- Input transaction features (V1-V28 + Amount)
- Get instant fraud detection results
- View fraud probability scores
- Receive clear recommendations

## 🛠️ Technologies Used
- **Python 3.x**
- **Streamlit** - Web application framework
- **scikit-learn** - Machine learning algorithms
- **pandas** - Data manipulation and analysis
- **numpy** - Numerical computations
- **pickle** - Model serialization
- **Jupyter Notebook** - Development and analysis

## 📊 Dataset
The dataset contains credit card transactions with:
- **Features**: V1-V28 (PCA-transformed features) + Amount
- **Target**: Class (0 = Normal, 1 = Fraud)
- **Size**: ~284K transactions
- **Note**: Dataset not included in repository due to size (download separately)

## 📁 Project Structure
```
Credit-Card-Fraud-Detection-using-ML/
├── main_app.py              # Streamlit web application
├── model_final.pkl          # Trained ML model
├── scaler.pkl              # Feature scaler
├── creditcard.csv          # Dataset (not tracked in git)
├── requirements.txt        # Python dependencies
└── README.md              # Project documentation
```

## 🔧 Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/apu9834/Credit-Card-Fraud-Detection-using-ML.git
cd Credit-Card-Fraud-Detection-using-ML
```

### 2. Install Dependencies
```bash
pip install streamlit scikit-learn pandas numpy pickle-mixin
```

### 3. Download Dataset
Download the credit card fraud dataset from [Kaggle](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud) and place `creditcard.csv` in the project root.

### 4. Run the Web Application
```bash
streamlit run main_app.py
```

## 🎯 How to Use

### Web Interface:
1. Run the Streamlit app: `streamlit run main_app.py`
2. Enter 29 feature values (V1-V28 + Amount) separated by commas
3. Click "Detect Fraud" to get prediction
4. View results with fraud probability and recommendations

### Example Input:
```
1.0, -2.5, 0.8, 1.2, -0.3, 0.5, -1.1, 0.2, 0.9, -0.7, 1.3, -0.4, 0.6, -0.8, 1.1, -0.2, 0.3, -0.9, 0.7, -1.4, 0.1, -0.5, 1.6, -0.6, 0.4, -1.0, 0.8, -0.3, 149.62
```

## 📈 Model Performance
- **Algorithm**: [Your ML algorithm here]
- **Accuracy**: [Your accuracy score]
- **Precision**: [Your precision score]
- **Recall**: [Your recall score]
- **F1-Score**: [Your F1 score]

## 🤝 Contributing
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit changes (`git commit -am 'Add new feature'`)
4. Push to branch (`git push origin feature/new-feature`)
5. Create Pull Request

## 👨‍💻 About
This is a personal project for learning and demonstrating machine learning concepts in fraud detection.

**Author:** [apu9834](https://github.com/apu9834)

## 🙏 Acknowledgments
- Dataset provided by Kaggle and the Machine Learning Group
- Scikit-learn community for excellent ML tools
- Streamlit for the amazing web framework

---
⭐ **If you found this project helpful, please give it a star!** ⭐