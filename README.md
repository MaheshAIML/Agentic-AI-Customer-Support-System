# Agentic AI Customer Support System

An end-to-end **Agentic AI** customer support assistant built with **LangGraph**, **LangChain**, **RAG (FAISS + HuggingFace)**, **Google Gemini**, **SQLite**, and **Streamlit** to automate policy Q&A, real-time order tracking, and support ticket creation.

---

## Why This Project Stands Out

Standard FAQ chatbots can only answer static questions. This system uses a **tool-calling LangGraph agent** powered by Google Gemini (`gemini-3.5-flash-lite`) that dynamically decides whether to:
1. Retrieve context from multi-PDF policy documents via **FAISS vector search**.
2. Execute structured **order-status lookups** for delivery tracking.
3. Log unresolved complaints directly into a persistent **SQLite** ticket database.

---

## Key Features

- **Autonomous Tool-Calling Agent:** Built with LangGraph to route user intent across custom `@tool` functions (`search_company_policy`, order lookup, and `create_ticket`).
- **Multi-PDF RAG Pipeline:** Loads documents from `knowledge_base/` via `PyPDFLoader`, splits text into semantic chunks (`chunk_size=500`, `chunk_overlap=50`), embeds using `sentence-transformers/all-MiniLM-L6-v2`, and indexes them in **FAISS**.
- **Persistent Ticket Management:** Stores escalated customer issues and damaged-item complaints in **SQLite** (`database.py`) for follow-up.
- **Clean Plain-Text Responses:** Parses structured LLM output into clear, human-readable answers inside the chat UI.
- **Interactive Streamlit UI:** Lightweight, real-time chat interface with secure `.env` API key management via `python-dotenv`.

---

## Architecture Flow

```text
User Query (Streamlit - app.py)
        │
        ▼
LangGraph Agent (agent.py + Google Gemini)
        │
        ├──► Policy / Product / Refund Q&A ──► FAISS Vector DB (rag_pipeline.py)
        ├──► Delivery / Order Status       ──► Order Lookup Tool (tools.py)
        └──► Complaint / Escalation        ──► Ticket Creation (database.py / SQLite)
        │
        ▼
Synthesized Plain-Text Response
```

---

## Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **LLM & Agent Orchestration** | Google Gemini (`gemini-3.5-flash-lite`), LangChain, LangGraph |
| **RAG & Embeddings** | FAISS, HuggingFace (`sentence-transformers/all-MiniLM-L6-v2`), PyPDFLoader |
| **Backend & Storage** | Python, SQLite3, python-dotenv |
| **Frontend** | Streamlit |

---

## Project Structure

```text
├── app.py                  # Streamlit chat interface
├── agent.py                # LangGraph agent & Gemini LLM orchestration
├── tools.py                # Custom @tool definitions (policy search, order tracking, tickets)
├── rag_pipeline.py         # PDF ingestion, chunking, embeddings & FAISS vector store
├── database.py             # SQLite schema & support ticket operations
├── knowledge_base/         # Refund, shipping, and product FAQ PDF documents
├── requirements.txt        # Python dependencies
└── .env                    # API credentials (GOOGLE_API_KEY)
```

---

## How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/MaheshAIML/Agentic-AI-Customer-Support-System.git](https://github.com/MaheshAIML/Agentic-AI-Customer-Support-System.git)
   cd Agentic-AI-Customer-Support-System
   ```

2. **Create a virtual environment and install dependencies:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Configure environment variables:**
   Create a `.env` file in the root directory and add your Gemini API key:
   ```env
   GOOGLE_API_KEY=your_api_key_here
   ```

4. **Run the application:**
   ```bash
   streamlit run app.py
   ```

---

## Example Prompts

- *"What is your refund policy?"* → Retrieves exact policy details from `knowledge_base/` via FAISS.
- *"Where is my order ORD101?"* → Calls the order lookup tool and returns live shipping status.
- *"My earbuds arrived damaged, please raise a support ticket."* → Logs a new complaint record into SQLite.

---

**Author:** Mahesh Reddy

