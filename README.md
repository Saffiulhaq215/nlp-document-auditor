# 🔍 Intelligent Document Auditor (NLP)

A production-grade NLP pipeline designed for automated document auditing. Built using **spaCy** for entity recognition and **FastAPI** for high-performance deployment.

## 🛠️ Tech Stack
- **NLP Engine:** spaCy (en_core_web_sm)
- **API Framework:** FastAPI
- **Dependency Management:** `uv`
- **Environment:** Docker (Containerized for production)

## 🚀 Key Features
- **Named Entity Recognition (NER):** Automatically extracts Organizations, Dates, and People.
- **Action Item Extraction:** Uses POS-tagging to identify tasks and verbs within the text.
- **Production Ready:** Fully containerized with an optimized Docker multi-stage build.

## 🏃 How to Run

1. **Build the Image:**
   ```cmd
   docker build -t nlp-auditor .