# 🧠 Local RAG System (Production-Grade)

A fully local, production-style Retrieval-Augmented Generation (RAG) system built using open-source LLMs and deployed with DevOps best practices.

---

## 🚀 Features

* ✅ Local LLM (no API cost, runs via Ollama)
* ✅ Hybrid Retrieval (BM25 + Vector Search)
* ✅ Cross-Encoder Re-ranking (improves answer quality)
* ✅ Evaluation Pipeline (RAGAS metrics)
* ✅ FastAPI Backend (REST API)
* ✅ Streamlit UI (interactive interface)
* ✅ Redis Caching (performance optimization)
* ✅ Async API handling (concurrent users)
* ✅ Streaming Responses (ChatGPT-like UX)
* ✅ Multi-user support (session-based isolation)
* ✅ Dockerized deployment
* ✅ CI/CD pipeline (GitHub Actions + EC2)

---

## 🧠 Architecture

User → Streamlit UI → FastAPI → RAG Pipeline
→ Hybrid Retrieval (BM25 + Embeddings)
→ Re-ranking → LLM (Ollama)
→ Redis Cache + ChromaDB

---

## 🧩 Tech Stack

* Python
* FastAPI
* Streamlit
* Ollama (LLaMA3)
* LangChain
* ChromaDB
* BM25 (rank-bm25)
* Sentence Transformers (re-ranking)
* Redis
* Docker
* GitHub Actions (CI/CD)
* AWS ECS, ECR
* Kubernetes (EKS)
* Prometheus, Grafana

---

## ⚙️ Setup (Local)

```bash
git clone <repo>
cd local-rag

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt
```

---

## ▶️ Run Application

### Start API

```bash
uvicorn app.api:app --reload
```

### Start UI

```bash
streamlit run app/ui.py
```

---

## 🐳 Docker

```bash
docker build -t rag-app .
docker run -p 8000:8000 rag-app
```

---

## 🔁 CI/CD

* Automated deployment using GitHub Actions
* Push to `main` triggers redeployment on EC2
* Uses SSH-based deployment strategy

---

## 📊 Monitoring
Prometheus (metrics)
Grafana (dashboards)
Tracks latency, throughput, cache efficiency
---

## 📊 Evaluation

Implemented evaluation using RAGAS:

* Faithfulness
* Answer Relevance
* Context Precision

---

## 🎯 Key Highlights

* Fully local GenAI system (no paid APIs)
* Combines semantic + keyword retrieval
* Production-style architecture with caching and async APIs
* Designed for scalability and real-world usage
* Scalable container architecture
* Observability + monitoring integrated

---

## 📌 Future Improvements

* Add vector DB scaling (FAISS / Pinecone)
* Deploy on Kubernetes (EKS)
* Add monitoring (Prometheus + Grafana)
* Implement authentication (JWT)

---

## 👨‍💻 Resume Summary

Built a production-grade local RAG system using LLaMA3 (Ollama), implementing hybrid retrieval, re-ranking, and evaluation pipelines. Exposed via FastAPI and deployed using Docker with a Streamlit UI, including caching, async processing, streaming responses, and multi-user support.

## Resume Summary-2

Built and deployed a production-grade RAG system using local LLMs with hybrid retrieval, re-ranking, and evaluation pipelines. Containerized with Docker and deployed on AWS ECS (Fargate) using ECR and ALB, integrated Redis caching (Elasticache), implemented CI/CD pipelines, and added observability with Prometheus and Grafana.
