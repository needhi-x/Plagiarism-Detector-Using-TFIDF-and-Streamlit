# 🧠 Plagix AI – Plagiarism Detection System (TF-IDF Based)

An AI-powered plagiarism detection system built using **TF-IDF Vectorization and Cosine Similarity** with a **Streamlit web interface**. The system compares documents, calculates similarity scores, identifies matched sentences, and visualizes plagiarism levels through an interactive dashboard.

---

## 🚀 Features

- 📄 Upload Original & Submitted Documents
- 🧠 TF-IDF based similarity detection
- 📊 Plagiarism score calculation
- 🔴 Sentence-level match detection
- 📈 Interactive pie chart visualization
- 🎨 Modern Streamlit UI with sidebar upload
- ⚡ Fast NLP-based processing pipeline

---

## 🧩 Tech Stack

- Python 🐍
- Streamlit 🎯
- Scikit-learn 🤖
- Pandas 📊
- Plotly 📈
- NLP (TF-IDF Vectorization + Cosine Similarity)

---

## 🏗️ Project Workflow

Input Documents  
→ Text Cleaning & Preprocessing  
→ Sentence Tokenization  
→ TF-IDF Vectorization  
→ Cosine Similarity Computation  
→ Sentence Matching  
→ Plagiarism Score Calculation  
→ Visualization & Report Generation  

---

## 📁 Folder Structure

```
Plagiarism-Detector/
│
├── app.py
├── pipeline/
│   └── preprocess.py
├── documents/
├── images/
├── requirements.txt
├── README.md
├── .gitignore
```

---

## ⚙️ How to Run

### 1️⃣ Clone Repository
```bash
git clone https://github.com/your-username/Plagiarism-Detector.git
cd Plagiarism-Detector
```

### 2️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 3️⃣ Run Application
```bash
streamlit run app.py
```

---

## 📊 Output Categories

- 🟢 Low Risk: 0–25%
- 🟡 Medium Risk: 25–65%
- 🔴 High Risk: 65%+

Example Output:

Plagiarism Score: 72%
Matched Sentences: 8
Total Sentences: 20

---

## 📸 Screenshots

###  Home UI
![ Home UI](images/home_ui.png)

### Analysis Dashboard
![Dashboard](images/document_preview.png)

### Graph Visualization
![Graph](images/chart.png)

---

## 🎯 Key Concepts Used

✔ TF-IDF Vectorization – converts text into numerical feature vectors  
✔ Cosine Similarity – measures similarity between documents  
✔ Sentence Matching – detects overlapping meaning/words  
✔ Streamlit UI – interactive web application  
✔ Data Visualization – Plotly charts for analysis  

---

## 📚 Learning Outcomes

- NLP preprocessing techniques  
- TF-IDF implementation  
- Cosine similarity computation  
- Streamlit UI development  
- Real-world plagiarism detection logic  
- Data visualization skills  

---

## 🚀 Future Improvements

- 🔥 BERT-based semantic similarity detection  
- 📄 PDF report download system  
- 🖍 Highlight matched words in UI  
- ☁ Deploy on Streamlit Cloud  
- 🔐 Authentication system  

---

## 👨‍💻 Author

**Nidhi Apotikar**

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub and share it with others.
