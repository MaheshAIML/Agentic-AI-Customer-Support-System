# Agentic AI Customer Support System

An AI-powered customer support system built using Agentic AI, Retrieval-Augmented Generation (RAG), LangChain, and Google Gemini to automate customer queries related to refunds, delivery, and product information.



## Technologies Used

Python

Streamlit

LangChain

LangGraph

Google Gemini

HuggingFace Embeddings

FAISS

SQLite

PyPDFLoader



## Features

Automated customer query handling using AI agents

Retrieve relevant information from PDF knowledge base documents

Answer refund, delivery, and product-related questions

Use RAG to provide context-aware responses

Generate intelligent responses using Google Gemini

Integrate tools for customer support operations

Store customer support data using SQLite

Interactive Streamlit user interface



## How to Run

Clone this repository.

Install dependencies. pip install -r requirements.txt

Create a .env file and add your Google API key. GOOGLE_API_KEY=your_api_key

Run the application. streamlit run app.py



## Project Structure

app.py – Streamlit frontend

agent.py – AI agent implementation

tools.py – Customer support tools

rag_pipeline.py – RAG implementation

database.py – Database operations

knowledge_base/ – PDF knowledge base documents

requirements.txt – Dependencies



## Author

Mahesh Reddy






Author
Mahesh Reddy
