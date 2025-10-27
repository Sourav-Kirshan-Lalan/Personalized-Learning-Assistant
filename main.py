from fastapi import FastAPI, UploadFile, HTTPException
from config import llm, embeddings
from utils.extractors import extract_pages_and_images, extract_slides_and_images, chunk_extracted_text
from utils.embeddings import create_multimodal_vectorstore
from chains.rag_chain import create_rag_chain
from chains.practice_chain import create_practice_chain, generate_practice_problems

import os, tempfile, logging
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = FastAPI(
    title="Personalized Learning Assistant RAG API",
    description="A multimodal Retrieval-Augmented Generation (RAG) API for personalized learning.",
    version="1.0.0"
)

# Global variables for vectorstore and chains
vectorstore = None
qa_chain = None
practice_chain = None


@app.get("/")
async def home():
    """Root endpoint showing basic API info"""
    return {
        "message": "Welcome to the Personalized Learning Assistant RAG API ",
        "status": "running",
        "endpoints": {
            "health": "/health",
            "upload_files": "/upload/",
            "chat": "/chat/",
            "practice": "/practice/"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "ok", "vectorstore_ready": vectorstore is not None}


@app.post("/upload/")
async def upload_files(pdf: UploadFile = None, pptx: UploadFile = None):
    """Upload and process PDF/PPTX files"""
    global vectorstore, qa_chain, practice_chain

    try:
        temp_dir = tempfile.mkdtemp()
        pdf_docs, pptx_docs = [], []

        if pdf:
            pdf_path = os.path.join(temp_dir, pdf.filename)
            with open(pdf_path, "wb") as f:
                f.write(await pdf.read())
            pdf_docs = extract_pages_and_images(pdf_path)
            logging.info(f"Processed PDF: {pdf.filename}")

        if pptx:
            pptx_path = os.path.join(temp_dir, pptx.filename)
            with open(pptx_path, "wb") as f:
                f.write(await pptx.read())
            pptx_docs = extract_slides_and_images(pptx_path)
            logging.info(f"Processed PPTX: {pptx.filename}")

        # Combine and chunk text data
        pdf_chunks = chunk_extracted_text(pdf_docs)
        pptx_chunks = chunk_extracted_text(pptx_docs)

        all_docs = pdf_chunks + pptx_chunks
        all_images = [img for d in pdf_docs + pptx_docs for img in d.get("images", [])]

        if not all_docs and not all_images:
            raise HTTPException(status_code=400, detail="No valid content extracted from uploaded files.")

        # Create multimodal vectorstore and RAG chains
        vectorstore = create_multimodal_vectorstore(all_docs, all_images, embeddings, llm)
        qa_chain = create_rag_chain(llm, vectorstore)
        practice_chain = create_practice_chain(llm)

        logging.info("Vectorstore and RAG chains successfully created.")

        return {"message": "Files processed and vectorstore created successfully."}

    except Exception as e:
        logging.error(f"Error in /upload/: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/chat/")
async def chat(question: str):
    """Query uploaded materials using RAG chain"""
    if not qa_chain:
        raise HTTPException(status_code=400, detail="Please upload files first.")
    try:
        response = qa_chain({"question": question})
        return {"answer": response["answer"]}
    except Exception as e:
        logging.error(f"Error in /chat/: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/practice/")
async def practice(query: str):
    """Generate practice problems from retrieved content"""
    if not vectorstore or not practice_chain:
        raise HTTPException(status_code=400, detail="Please upload files first.")
    try:
        retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
        problems = generate_practice_problems(query, retriever, practice_chain)
        return {"practice_problems": problems}
    except Exception as e:
        logging.error(f"Error in /practice/: {e}")
        raise HTTPException(status_code=500, detail=str(e))