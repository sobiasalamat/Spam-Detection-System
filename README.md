# 📧 Spam Detection System – Machine Learning

A simple and interactive Machine Learning web application that detects whether a message is **Spam** or **Ham (Not Spam)**. Built using Python, Scikit-learn, and Streamlit for real-time message classification.

---

## 🚀 About

The Spam Detection System is designed to automatically identify unwanted or spam messages using Machine Learning techniques. The application processes user-input text, transforms it using TF-IDF vectorization, and predicts whether the message is spam or legitimate.

This project demonstrates the complete Machine Learning workflow, including data preprocessing, feature extraction, model training, evaluation, and deployment through a Streamlit web application.

---

## 🛠️ Features

• Real-time spam message detection
• Simple and user-friendly Streamlit interface
• Machine Learning-based classification model
• TF-IDF feature extraction
• Fast and accurate predictions
• Easy-to-use web application

---

## 🧰 Built With

🐍 Python
🤖 Scikit-learn
📊 Pandas
🔢 NumPy
🌐 Streamlit
💾 Pickle

---

## 📁 Project Structure

```text
Spam-Detection-System/
│
├── main.py
├── preprocessing.py
├── spam_detector_model.pkl
├── tfidf_vectorizer.pkl
├── README.md
├── pyproject.toml
├── .python-version
├── .gitignore
└── uv.lock
```

---

## 🚀 Getting Started

### ✔️ Prerequisites

Make sure Python 3 is installed on your machine.

### 📥 Install & Run

1. Clone the repository:

```bash
git clone https://github.com/your-username/spam-detection-system.git
```

2. Open the project folder:

```bash
cd spam-detection-system
```

3. Install required packages:

```bash
pip install -r requirements.txt
```

4. Run the Streamlit application:

```bash
streamlit run main.py
```

---

## 📖 Usage

1. Open the application in your browser.
2. Enter a message in the input field.
3. Click the **Predict** button.
4. The model analyzes the text and predicts:

   * **Spam**
   * **Ham (Not Spam)**
5. View the result instantly.

---

## 🧪 Example

```text
Input Message:
"Congratulations! You have won a free iPhone. Click here to claim now."

Prediction:
Spam
```

```text
Input Message:
"Hello, how are you doing today?"

Prediction:
Ham (Not Spam)
```

---

## 🖋️ Contributing

Contributions are welcome! You can:

• Improve model accuracy
• Add new features and functionalities
• Enhance the user interface
• Optimize preprocessing techniques
• Improve project documentation

Feel free to open an issue or submit a pull request.

---

## 📜 License

This project is open-source and free to use for learning and educational purposes.

---

## 📌 Notes

• This project is intended for educational and portfolio purposes.
• The prediction accuracy depends on the quality of the training data and model.
• Future improvements may include support for multiple languages and advanced classification techniques.
