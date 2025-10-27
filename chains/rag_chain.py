from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory
from utils.prompts import qa_prompt

def create_rag_chain(llm, vectorstore):
    memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True, input_key="question")
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    chain = ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=retriever,
        memory=memory,
        combine_docs_chain_kwargs={"prompt": qa_prompt}
    )
    return chain
