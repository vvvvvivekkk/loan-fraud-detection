# Loan Fraud & Harassment Detection System

A machine learning + NLP-based system designed to analyze text messages related to digital loan apps and detect **scams, harassment, cyber threats, and legitimate financial notifications**. Built using **Sentence-BERT embeddings + Logistic Regression + Streamlit UI**, the project aims to support cyber safety, reduce financial fraud, and create structured evidence for reporting abuse.

---

## 📜 Abstract

With the rise of unauthorized loan apps and digital financial fraud, individuals are increasingly targeted with abusive recovery calls, blackmail, UPI payment scams, and identity theft. Traditional spam filters fail because these messages use social engineering tactics instead of standard keywords.

This project introduces an **AI-powered classifier that detects suspicious and harmful messages**, categorizing them into:

- **Scam / Fraud**
- **Threat / Blackmail**
- **Harassment / Abuse**
- **Legit Financial Messages**

We combine **Sentence-BERT embeddings, a custom labeled dataset (merged from Kaggle + synthetic samples), and a rule-augmented ML classifier**. A Streamlit interface allows users to analyze text and review risk severity.

This system can be extended to:
- Automate cybercrime reports
- Support legal evidence analysis
- Integrate into WhatsApp / SMS monitoring apps

---

## 🚀 Features

- Detects **Scam, Threat, Harassment & Legit** messages
- **Severity classification** (Low / Medium / High)
- Uses **Sentence-BERT ("all-MiniLM-L6-v2")** embeddings
- Trained on mixed dataset: Kaggle + Generated loan fraud samples
- Web UI built using Streamlit
- Modular dataset pipeline with merging, cleaning, generation scripts

---

## 🧠 Tech Stack

| Layer | Technology |
|------|------------|
| Language | Python |
| Web UI | Streamlit |
| Embeddings | Sentence-BERT |
| Model | Logistic Regression |
| Data | Kaggle + Synthetic Dataset |
| Tools | Pandas, Sklearn, HuggingFace, KaggleHub |

---

## 📂 Folder Structure

loan-fraud-detection/
│── app.py # Streamlit UI
│── model.py # Train classifier
│── clean_dataset.py # Cleanup labels
│── merge_datasets.py # Merge Kaggle datasets
│── build_loan_dataset.py # Generate synthetic fraud data
│── download_datasets.py # Auto-fetch datasets
│── requirements_loan.txt # Dependencies
│── README.md
│
├── models/
│ ├── model.pkl
│ └── embedder.pkl
│
├── data_raw/ # Raw datasets (ignored in Git)
└── cleaned_dataset.csv # Final processed dataset

---

## 🔧 Setup & Installation

### **Clone the Repo**

```bash
git clone https://github.com/vvvvvivekkk/loan-fraud-detection.git
cd loan-fraud-detection
Install Dependencies
bash
Copy code
pip install -r requirements_loan.txt
(If using conda)

bash
Copy code
conda activate base
pip install -r requirements_loan.txt
🧪 Train the Model
bash
Copy code
python model.py
This will generate:

Copy code
model.pkl
embedder.pkl
🌐 Run Web App
bash
Copy code
streamlit run app.py
→ Open browser: http://localhost:8501

