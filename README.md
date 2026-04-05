# 📊 LLM-Based Review Sentiment Analyzer

## ✨ About the Project

This project analyzes product reviews and classifies them into **positive, negative, or neutral** sentiments using a pre-trained transformer model.  
It was built to understand how a full NLP pipeline works — from scraping data to generating predictions.

---

## ⚙️ What It Does

- Scrapes product reviews from the web  
- Cleans and preprocesses text  
- Uses an LLM-based model for sentiment analysis  
- Saves results in a CSV file  

---

## 🧠 Model Used

We use:

`cardiffnlp/twitter-roberta-base-sentiment`

It classifies text into:
- 😊 Positive  
- 😐 Neutral  
- 😡 Negative  

---

## 🛠️ Tech Stack

Python, Hugging Face Transformers, PyTorch, Pandas, BeautifulSoup, NLTK

---


## ⚠️ Note

Make sure not to push sensitive files like `.env` or API keys.  
They are added to `.gitignore` for safety.

---

## 🚀 How to Run

```bash
pip install -r requirements.txt
python main.py
