# Agentic AI Customer Support System

An AI-powered customer support app built with **LangGraph**, **LangChain**, **RAG (FAISS)**, **Google Gemini**, **SQLite**, and **Streamlit**. It answers policy questions from PDFs, checks order status, and creates support tickets automatically.

## What It Does
- **Answers Policy Questions:** Searches your PDF documents (refunds, shipping, FAQs) to give accurate answers.
- **Checks Order Status:** Looks up live delivery details (like `ORD101`).
- **Creates Support Tickets:** Saves customer complaints (like damaged items) into a SQLite database.
- **Simple Chat UI:** Easy-to-use web interface built with Streamlit.

## Tech Stack
- **AI & Agent:** Google Gemini (`gemini-3.5-flash-lite`), LangChain, LangGraph
- **Search (RAG):** FAISS, HuggingFace (`all-MiniLM-L6-v2`), PyPDFLoader
- **App & Database:** Python, Streamlit, SQLite3

## Project Files
```text
├── app.py              # Streamlit chat UI
├── agent.py            # AI agent & Gemini setup
├── tools.py            # Policy search, order lookup & ticket tools
├── rag_pipeline.py     # PDF reader & FAISS search
├── database.py         # SQLite database for tickets
├── knowledge_base/     # Company PDF documents
├── requirements.txt    # Required Python packages
└── .env                # Your GOOGLE_API_KEY
```

## How to Run
1. **Clone the repo:**
   ```bash
   git clone [https://github.com/MaheshAIML/Agentic-AI-Customer-Support-System.git](https://github.com/MaheshAIML/Agentic-AI-Customer-Support-System.git)
   cd Agentic-AI-Customer-Support-System
   ```
2. **Install packages:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Add your API key:**
   Create a `.env` file and add:
   ```env
   GOOGLE_API_KEY=your_api_key_here
   ```
4. **Start the app:**
   ```bash
   streamlit run app.py
   ```

## Try Asking
- *"What is your refund policy?"*
- *"Where is my order ORD101?"*
- *"My earbuds arrived damaged, please create a ticket."*

---


**Author:** Mahesh Reddy

