# Exam Feedback Classification using NLP

## 📌 Project Overview

This project performs **Exam Feedback Classification** using **Natural Language Processing (NLP)** and **Machine Learning**.

Students submit feedback through **Google Forms**, and the responses are stored in an **Excel dataset**. The system processes this text feedback and automatically classifies the **exam difficulty level** into:

* Easy
* Moderate
* Difficult

The project uses **TF-IDF (Term Frequency–Inverse Document Frequency)** for text feature extraction and **Naive Bayes** for classification.

---

## 🎯 Objective

The main objective of this project is to automatically analyze student exam feedback and determine the **difficulty level of the examination** using NLP techniques.

---

## ⚙️ Technologies Used

* **Python**
* **Natural Language Processing (NLP)**
* **Scikit-learn**
* **Pandas**
* **TF-IDF Vectorization**
* **Naive Bayes Classifier**
* **Google Forms (Data Collection)**

---

## 🗂 Project Structure

exam-feedback-classification
│
├── exam_feedback_classification.py
├── exam_feedback.xlsx
├── classified_exam_feedback.xlsx
└── README.md

---

## 🔄 Project Workflow

1. Students submit exam feedback through **Google Forms**.
2. Responses are automatically stored in **Google Sheets**.
3. The responses are downloaded as an **Excel file (.xlsx)**.
4. The Python script reads the Excel dataset.
5. NLP techniques convert the text into numerical features using **TF-IDF**.
6. A **Naive Bayes classifier** is trained on the feedback data.
7. The system predicts the exam difficulty level.
8. The classified results are saved into a new Excel file.

---

## 🧠 NLP Process

1. **Text Collection** – Collect feedback from Google Forms.
2. **Text Preprocessing** – Clean and normalize the text.
3. **Feature Extraction** – Convert text into numeric features using TF-IDF.
4. **Model Training** – Train a Naive Bayes classifier.
5. **Text Classification** – Classify feedback into Easy, Moderate, or Difficult.
6. **Output Generation** – Store predictions in an Excel file.

---

## 💻 Installation

Install the required libraries using pip:

pip install pandas scikit-learn openpyxl

---

## ▶️ How to Run the Project

1. Collect student feedback using **Google Forms**.
2. Download the responses as an **Excel file**.
3. Rename the Excel file as:

exam_feedback.xlsx

4. Place the file in the project folder.
5. Run the Python script:

python exam_feedback_classification.py

---

## 📊 Output

After execution, a new file will be generated:

classified_exam_feedback.xlsx

This file contains:

* Student feedback
* Generated labels
* Predicted exam difficulty level

---

## 📄 Example Output

| Feedback                      | Predicted Difficulty |
| ----------------------------- | -------------------- |
| The exam was very easy        | Easy                 |
| Paper was manageable          | Moderate             |
| Questions were very difficult | Difficult            |

---

## 🚀 Applications

* Educational feedback analysis
* Exam difficulty evaluation
* Student sentiment analysis
* Automated feedback processing

---

## 🔮 Future Improvements

* Integrate **Deep Learning models (LSTM / BERT)**
* Build a **web interface for real-time feedback analysis**
* Connect directly to **Google Sheets API**
* Add **visualization dashboard for feedback insights**

---

## 👨‍💻 Author

Student NLP Project

---
