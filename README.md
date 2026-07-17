# 🤖 AI Customer Support Chatbot

## 📌 Overview

AI Customer Support Chatbot is a production-ready Retrieval-Augmented Generation (RAG) application that answers customer questions using company knowledge documents.

The project combines FastAPI for the backend, Streamlit for the frontend, LangChain for orchestration, FAISS for vector search, and Google Gemini for response generation.

---

## 🎯 Objective

- Build an AI-powered customer support system
- Create a REST API using FastAPI
- Develop an interactive Streamlit interface
- Implement document-based question answering

---

## 🧠 Workflow

```text
Customer Question
        ↓
FastAPI Backend
        ↓
FAISS Similarity Search
        ↓
LangChain
        ↓
Gemini LLM
        ↓
Answer Generation
        ↓
Streamlit Frontend
```

---

## 📂 Project Structure

```text
ai-customer-support-chatbot/

├── backend/
│   ├── main.py
│   ├── rag_engine.py
│   └── requirements.txt
│
├── frontend/
│   └── app.py
│
├── data/
│   └── faq.txt
│
└── README.md
```

---

## 🛠 Technologies Used

- Python
- FastAPI
- Streamlit
- LangChain
- FAISS
- Google Gemini API

---

## 🚀 Installation

```bash
pip install -r backend/requirements.txt
```

---

## 🚀 Run Backend

```bash
uvicorn backend.main:app --reload
```

---

## 🚀 Run Frontend

```bash
streamlit run frontend/app.py
```

---

## ✨ Features

- Customer Support Chatbot
- FastAPI REST API
- Streamlit UI
- Vector Search
- Document-based Q&A
- RAG Pipeline
- Gemini Integration

---

## 🎓 Learning Outcomes

- FastAPI Development
- Streamlit Development
- LangChain
- FAISS
- RAG Architecture
- Google Gemini API
- Production AI Backend

---

## 👨‍💻 Author

Harsh Chauhan
