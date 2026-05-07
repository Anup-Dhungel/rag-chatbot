🧠 RAG Chatbot (LangGraph + Groq + Streamlit)
📌 Overview

This project is a Retrieval-Augmented Generation (RAG) chatbot built using LangGraph, Groq LLM, and Streamlit.

It allows users to:

💬 Chat with an AI assistant
📄 Upload and query PDF documents
🔍 Get context-aware answers using RAG pipeline
🧠 Maintain conversation memory using LangGraph
⚡ Use fast inference via Groq LLM
🚀 Features
📄 PDF Question Answering (RAG)
💬 Multi-chat thread support
🧠 Context-aware AI responses
⚡ Fast LLM inference using Groq
🔄 LangGraph workflow orchestration
📂 Document ingestion & retrieval system
🖥️ Streamlit interactive UI
🛠️ Tech Stack
Python 🐍
Streamlit 🎈
LangChain 🔗
LangGraph 🧠
Groq API ⚡
FAISS (Vector Database)
PyPDF 📄
dotenv
📁 Project Structure
.
├── streamlit_rag_frontend.py     # Streamlit UI
├── langgraph_rag_backend.py      # LangGraph RAG logic
├── requirements.txt              # Dependencies
├── .gitignore                    # Ignore sensitive files
└── README.md                     # Project documentation
⚙️ Installation
1️⃣ Clone the repository
git clone https://github.com/your-username/rag-chatbot.git
cd rag-chatbot
2️⃣ Create virtual environment
python -m venv venv
venv\Scripts\activate   # Windows
3️⃣ Install dependencies
pip install -r requirements.txt
4️⃣ Setup environment variables

Create a .env file in the root directory:

GROQ_API_KEY=your_groq_api_key_here
5️⃣ Run the application
streamlit run streamlit_rag_frontend.py
