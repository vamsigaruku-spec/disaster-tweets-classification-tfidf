# 🌪️ Disaster Tweet Management NLP

An **NLP-based Machine Learning project** that automatically classifies tweets as **Disaster-related** or **Not Disaster-related** using **TF-IDF Vectorization and Logistic Regression**.

🔗 **Live Demo:**  https://disaster-tweet-management-nlp-3l23z5vkgtxpjay2yghgkk.streamlit.app/
---

## 🧩 Problem Statement

During disasters, social media generates thousands of tweets in real time. Identifying useful information manually can be difficult and time-consuming.

🎯 This project automatically classifies tweets into:

* 🚨 `1` → Disaster-related
* 💬 `0` → Not Disaster-related

The system can act as an **information-filtering tool** to help prioritize potentially relevant disaster-related content.

---

## 🔄 NLP Workflow

```text
📝 Raw Tweet
     ↓
🧹 Text Preprocessing
     ↓
🔢 TF-IDF Vectorization
     ↓
🤖 Logistic Regression
     ↓
🎯 Prediction
     ↓
🚨 Disaster / 💬 Not Disaster
```

### 🧹 Text Preprocessing

* 🔤 Lowercasing
* 🔗 Removing URLs
* ✂️ Removing special characters
* 🔠 Tokenization
* 🛑 Stopword removal
* 🧽 Text cleaning

---

## 🧠 Machine Learning

### 🔢 TF-IDF

Converts text into numerical features by measuring the importance of words within the dataset.

### 📈 Logistic Regression

Uses the TF-IDF features to perform **binary classification**.

It was selected because it is:

* ⚡ Fast and efficient
* 📚 Effective for high-dimensional text data
* 🔍 Relatively interpretable
* 🎯 A strong baseline for NLP classification

---

## 📊 Model Evaluation

The model can be evaluated using:

📌 **Accuracy** | 🎯 **Precision** | 🔎 **Recall** | ⚖️ **F1-Score** | 📉 **Confusion Matrix**

🚨 **Recall is especially important** because failing to identify a genuine disaster-related tweet can be more critical than incorrectly flagging an unrelated tweet.

---

## 🌐 Deployment

The trained ML model and TF-IDF vectorizer are saved as `.pkl` files and integrated into a **Streamlit web application**.

👤 User enters a tweet
⬇️
🧹 Text is processed
⬇️
🔢 TF-IDF converts it into features
⬇️
🤖 Model predicts the class
⬇️
🎯 Result is displayed

🔗 **Try the Application:**
https://disaster-tweet-management-nlp-3l23z5vkgtxpjay2yghgkk.streamlit.app/

---

## 📂 Project Structure

```text
Disaster-Tweet-Management-NLP/
│
├── 🐍 app.py
├── 🤖 logistic_model.pkl
├── 🔢 tfidf_vectorizer.pkl
├── 📊 tweets.csv
├── 📦 requirements.txt
└── 📖 README.md
```

---

## 🛠️ Technologies Used

🐍 **Python**
🧠 **NLP / NLTK**
🔢 **TF-IDF**
🤖 **Scikit-learn**
📈 **Logistic Regression**
🌐 **Streamlit**
🔗 **Git & GitHub**
☁️ **Google Colab**

---

## 🚀 Future Improvements

🔹 Compare with **SVM, Naive Bayes and XGBoost**
🔹 Implement **Word2Vec / FastText**
🔹 Build **LSTM / GRU / BERT** models
🔹 Add **disaster-type classification**
🔹 Extract locations using **NER**
🔹 Explore **real-time social-media monitoring**

---

## 👩‍💻 Author

### Garuku vamsi

🎯 Aspiring Data Scientist
💡 Machine Learning | NLP | Python | Data Analytics


       disaster managemnt readme update , change your live demo link
