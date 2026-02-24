---
title: Reborn — AI-Powered Deep Learning Exam Engine
emoji: 🧠
colorFrom: blue
colorTo: purple
sdk: docker
app_file: app.py
pinned: false
---

# 🧠 Reborn — AI-Powered Deep Learning Exam Engine

> Transforming course material into adaptive AI-driven exam simulations.

Developed by **Roger Braun (Rogersurf)**  
Machine Learning | Artificial Intelligence | Energy Systems

---

## 🚀 Overview

Reborn is an AI-powered exam preparation engine designed specifically for Deep Learning and Artificial Intelligence students.

The system transforms raw course material into structured multiple-choice questions using Large Language Models (LLMs), and provides a complete interactive exam simulation environment.

This project demonstrates:

- Applied LLM integration
- Robust JSON parsing & sanitization
- Clean OOP-based architecture
- Session state management
- Practical AI system design

---

## 🏗 System Architecture
PDF Upload
↓
Text Extraction
↓
Chunking
↓
LLM Question Generation
↓
SQLite Persistence
↓
Session Engine
↓
Evaluation & Review

---


### Architecture Layers

- **Services Layer** — AI generation and processing logic  
- **Domain Layer** — Question entity modeling  
- **Data Layer** — SQLite database persistence  
- **Session Engine** — Exam lifecycle management  
- **UI Layer** — Streamlit interface  

---

## 🧠 AI Integration

Reborn integrates with the Hugging Face Inference API for structured question generation.

Key features:

- Chat-based structured JSON generation
- Robust sanitization against malformed LLM outputs
- Automatic normalization of inconsistent option formats
- Safe parsing of imperfect model responses

This ensures system stability even when LLM responses are not strictly valid JSON.

---

## 🖥 Features

- Upload Deep Learning PDF material
- Automatic AI-based question generation
- Configurable number of exam questions
- Question navigation (Previous / Next)
- Persistent answer saving
- Final score calculation
- Review only incorrect questions
- Restart full exam session

---

## 🧪 Example Question

**What is the discrete analog of differentiation in optimization?**

- A) Integration  
- B) Differencing  
- C) Gradient Descent  
- D) Backpropagation  

Correct answer: **Differencing**

---

## 🛠 Tech Stack

- Python 3.13
- Streamlit
- Hugging Face Hub (Inference API)
- SQLite
- Regex-based JSON sanitization
- Object-Oriented Programming (OOP)

---

## 🔐 Environment Variables

Create a `.env` file in the project root:
HF_TOKEN=your_huggingface_token_here

Never commit your token to GitHub.

---

## 📦 Installation

```bash
git clone https://github.com/YOUR_USERNAME/reborn.git
cd reborn

uv venv
source .venv/bin/activate

pip install -r requirements.txt

streamlit run app.py

⚠ Disclaimer

This project is for educational and research purposes.

Uploaded materials remain local and are not redistributed.

👤 Author

Roger Braun (Rogersurf)
Machine Learning Engineer
AI Systems & Optimization