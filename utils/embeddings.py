import io, base64
from langchain_community.vectorstores import Chroma
from langchain_core.messages import HumanMessage

def encode_image(pil_image):
    buffer = io.BytesIO()
    pil_image.save(buffer, format="jpeg")
    return base64.b64encode(buffer.getvalue()).decode("utf-8")

def summarize_image(encoded_image, llm):
    prompt = [
        HumanMessage(content=[
            {"type": "text", "text": "Describe the content of this image."},
            {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{encoded_image}"}}
        ])
    ]
    response = llm.invoke(prompt)
    return response.content

def create_multimodal_vectorstore(docs, images, embeddings_model, llm_model):
    vectorstore = Chroma(collection_name="multimodal_rag", embedding_function=embeddings_model)
    # Add text chunks
    if docs:
        texts = [d["text"] for d in docs]
        metas = [{"source": d["source"]} for d in docs]
        vectorstore.add_texts(texts=texts, metadatas=metas)
    # Add image summaries
    if images:
        img_texts, img_metas = [], []
        for img_data in images:
            enc = encode_image(img_data["image"])
            desc = summarize_image(enc, llm_model)
            img_texts.append(desc)
            img_metas.append({"source": f"page_{img_data.get('page', img_data.get('slide'))}", "type": "image"})
        vectorstore.add_texts(texts=img_texts, metadatas=img_metas)
    return vectorstore
