import streamlit as st
import pickle

# App title
st.title("📩 Spam Message Classifier")

st.write("Enter a message to check whether it is Spam or Not Spam")

# Load trained model
with open("spam_classifier.pkl", "rb") as file:
    model = pickle.load(file)

# User input
message = st.text_area("Enter your message here")

# Prediction
if st.button("Predict"):
    if message.strip() == "":
        st.warning("Please enter a message")
    else:
        prediction = model.predict([message])[0]
        if prediction == 1:
            st.error("🚨 This message is SPAM")
        else:
            st.success("✅ This message is NOT SPAM")
