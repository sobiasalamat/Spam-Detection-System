from preprocessing import *
import streamlit as st
import joblib

# ==========================================
# STEP 1: Load the AI Model & Vectorizer
# ==========================================
# We use @st.cache_resource so the app loads the files only once.
# This makes your web app much faster!
@st.cache_resource
def load_ai_tools():
    # Load the trained model
    model = joblib.load('spam_detector_model.pkl')

    # Load the text-to-numbers translator (vectorizer)
    vectorizer = joblib.load('tfidf_vectorizer.pkl')

    return model, vectorizer

# Call the function to actually load them into memory
ai_model, ai_vectorizer = load_ai_tools()


# ==========================================
# STEP 2: Build the Web Page (UI)
# ==========================================
st.title("📬 AI Spam Detector Web App")
st.write("Welcome! Type a message below and our AI will tell you if it is **Spam** or **Normal (Ham)**.")

# Create a big text box for the user to type their message
user_message = st.text_area("Enter your message here:", placeholder="e.g., Congratulations! You won a $1000 Walmart gift card. Click here!")

# Create a button that the user will click to test the message
if st.button("Check Message 🔍"):

    # Check if the user actually typed something
    if user_message.strip() == "":
        st.warning("Please type a message first!")

    else:
        # ==========================================
        # STEP 3: Make the Prediction!
        # ==========================================

        # A. Convert the user's text into numbers (using the vectorizer we saved)
        # Note: We put user_message inside a list [user_message] because the tool expects a list of texts
        clean_message = text_preprocessing(user_message)
        message_numbers = ai_vectorizer.transform([clean_message])

        # B. Give the numbers to the AI model to predict
        # It will return a list with one answer, like [1] or [0].
        # We use [0] at the end to just grab the number itself.
        prediction = ai_model.predict(message_numbers)[0]

        # C. Show the result on the screen!
        # Remember: 1 = Spam, 0 = Ham (Normal)
        if prediction == 1:
            st.error("🚨 **WARNING:** This message looks like **SPAM!**")
        else:
            st.success("✅ **SAFE:** This looks like a **Normal** message.")
            st.balloons() # Drops some celebration balloons on the screen!