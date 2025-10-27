from langchain.chains import LLMChain
from utils.prompts import practice_prompt

def create_practice_chain(llm):
    return LLMChain(llm=llm, prompt=practice_prompt)

def generate_practice_problems(query, retriever, chain):
    docs = retriever.get_relevant_documents(query)
    context = "\n\n".join([d.page_content for d in docs])
    return chain.run(context=context)
