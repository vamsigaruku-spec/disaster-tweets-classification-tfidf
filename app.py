import streamlit as st
import joblib

# Load saved model and vectorizer
model = joblib.load("logistic_model.pkl")
tfidf = joblib.load("tfidf_vectorizer.pkl")

# App title
st.title("🌪️ Disaster Tweet Management")
st.write("Classify tweets as **Disaster-related** or **Not Disaster-related** using Logistic Regression + TF-IDF.")

# Single tweet input
user_input = st.text_area("Enter a tweet:")

if st.button("Classify"):
    if user_input.strip() != "":
        # Transform input
        input_tfidf = tfidf.transform([user_input])
        
        # Predict
        prediction = model.predict(input_tfidf)[0]
        proba = model.predict_proba(input_tfidf)[0]

        # Display result with confidence
        if prediction == 1:
            st.error(f"🚨 Classified as **Disaster-related** (Confidence: {proba[1]*100:.2f}%)")
        else:
            st.success(f"✅ Classified as **Not Disaster-related** (Confidence: {proba[0]*100:.2f}%)")
    else:
        st.warning("Please enter a tweet before classifying.")
