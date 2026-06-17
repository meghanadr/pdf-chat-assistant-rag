# 📄 PDF Chat Assistant using RAG, LangChain, ChromaDB and Streamlit

A production-style PDF Chat Assistant that allows users to ask questions from PDF documents using Retrieval-Augmented Generation, also known as RAG.

The system extracts text from PDF files, chunks the content, generates embeddings, stores them in a Chroma vector database, retrieves relevant chunks based on the user query, and generates grounded answers using an OpenAI LLM.

---

## 🚀 Features

- Upload/read PDF documents
- Extract text from PDF files
- Split documents into meaningful chunks
- Generate embeddings using OpenAI Embeddings
- Store and retrieve vectors using ChromaDB
- Ask natural language questions from PDF content
- Generate answers using GPT model
- Source-aware retrieval
- Streamlit-based interactive chat UI
- Modular code structure for production-readiness

---

## 🧠 Tech Stack

- Python
- LangChain
- OpenAI API
- ChromaDB
- Streamlit
- python-dotenv
- PyPDF/PDF loader

---

## 🏗️ Architecture

```text
PDF Document
     ↓
Document Loader
     ↓
Text Chunking
     ↓
OpenAI Embeddings
     ↓
Chroma Vector Database
     ↓
Retriever
     ↓
LLM Prompt with Context
     ↓
Answer in Streamlit Chat UI