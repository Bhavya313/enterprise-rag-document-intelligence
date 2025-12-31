# Enterprise RAG-Based Document Intelligence Platform

An enterprise-grade Retrieval-Augmented Generation (RAG) system that enables document ingestion and context-aware question answering using semantic search.

---

## 🔍 Problem Statement
Large Language Models hallucinate when they lack access to private or domain-specific documents. This project solves that by grounding responses in retrieved document context using a RAG architecture.

---

## 🧠 Solution Overview
This system ingests PDF documents, splits them into semantic chunks, generates embeddings, stores them in a vector database, retrieves relevant context using similarity search, and generates grounded responses.

---

## 🏗️ Architecture

**Backend**
- FastAPI for orchestration and APIs
- FAISS for vector similarity search
- SentenceTransformers for local embeddings

**Frontend**
- Streamlit for interactive document Q&A

---

## 🔄 RAG Flow


