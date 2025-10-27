# 🎓 Personalized Learning Assistant Multi Model RAG

**Personalized Learning Assistant** is a **multimodal Retrieval-Augmented Generation (RAG)** system I built to demonstrate how **AI can revolutionize learning experiences** through text–image understanding and personalized interaction.

The system allows users  especially students and educators to **upload learning materials such as PDFs or PowerPoint slides**.  
It then automatically extracts both **text and visual information (like diagrams and figures)**, creating a **multimodal knowledge base** that can be queried using natural language.

### 🚀 Key Features

- 💬 **Chat with Study Materials:** Ask questions about your notes, slides, or research papers and get accurate, grounded answers.  
- 🧩 **AI-Generated Practice Problems:** Dynamically generates conceptual and quiz-style questions based on the content.  
- 🖼️ **Multimodal Reasoning:** Understands both text and images using embeddings for richer, more contextual responses.  
- ⚙️ **Seamless RAG Pipeline:** Combines retrieval, embeddings, and large language models for adaptive knowledge interaction.  

---

### 🧰 Tech Stack

- **Backend:** FastAPI  
- **Frontend:** Streamlit 
- **LLM & Embeddings:** OpenAI / Azure OpenAI  
- **Frameworks:** LangChain, Chroma for vector storage  
- **Languages & Tools:** Python, NumPy, Pandas, PyMuPDF, OpenCV  


------------------------------------------------------------------------

## 🧩 Project Structure

    📂 personalized-learning-assistant/
    ├── main.py                     # FastAPI backend (RAG API)
    ├── app.py                      # Streamlit frontend
    ├── chains/
    │   ├── rag_chain.py            # RAG chain for Q&A
    │   └── practice_chain.py       # Practice problem generation
    ├── utils/
    │   ├── extractors.py           # PDF/PPTX extractors
    │   ├── embeddings.py           # Multimodal vectorstore creation
    │   └── prompts.py              # Prompt templates
    ├── requirements.txt            # Dependencies
    └── README.md                   # Project documentation

------------------------------------------------------------------------

## 🧠 API Endpoints

  Endpoint       Method   Description
  -------------- -------- -------------------------------------
  `/`            GET      Root endpoint with basic info
  `/health`      GET      Health check endpoint
  `/upload/`     POST     Upload and process PDF/PPTX files
  `/chat/`       POST     Ask questions from uploaded content
  `/practice/`   POST     Generate practice problems

------------------------------------------------------------------------

## 🖥️ Streamlit UI Overview

-   **Sidebar:** Upload your PDF/PPTX files\
-   **💬 Chat Tab:** Ask natural questions using RAG chain\
-   **📝 Practice Problems Tab:** Generate practice problems based on
    your material\
-   **Chat Input:** Always fixed at the bottom of the screen

------------------------------------------------------------------------

## 💡 Example Workflow

1.  Upload your lecture slides and notes\
2.  Chat naturally --- "Explain the topic on slide 5"\
3.  Generate quiz-style practice problems\
4.  Improve comprehension interactively!
