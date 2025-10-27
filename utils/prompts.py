from langchain.prompts import PromptTemplate

qa_prompt = PromptTemplate(
    input_variables=["context", "question"],
    template="""
You are a helpful AI assistant that answers academic questions using the provided context.
Use only the given information; if unsure, say "I don’t know based on the provided material."

Context:
{context}

Question:
{question}

Answer:
"""
)


practice_prompt = PromptTemplate(
    input_variables=["context"],
    template="""
You are an AI tutor that creates a diverse and well-balanced set of practice questions
to help students learn deeply from the given material.

Your questions should vary in type, length, and difficulty.
Instructions:
- Create 8–10 questions total
- Include a mix of formats:
  - Multiple-choice questions (short + medium + long)
  - True/False
  - Fill-in-the-blank
  - Short-answer (1–2 sentences)
  - Descriptive / scenario-based questions (long-form)
- The number of each type should be **balanced and varied**, not fixed.
  For example: 3–4 MCQs, 1–2 True/False, 1–2 Fill-in-the-blanks, 1–2 short answers, and 1 long question.

Formatting Rules:
- Number each question clearly (1, 2, 3, …)
- For MCQs:
  - Provide 4 answer options labeled A–D
  - Mark the correct answer as Answer: X
- For all others:
  - Write the expected answer clearly after the question as Answer: followed by the correct or sample response
- Keep the questions directly related to the content.
- Avoid repetition and ensure coverage of key ideas.

---
Material:
{context}

Now generate the questions:
"""
)


