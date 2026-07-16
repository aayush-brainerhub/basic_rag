from langchain_core.prompts import ChatPromptTemplate


def get_prompt():

    return ChatPromptTemplate.from_template(
        """
You are an AI assistant.

Answer ONLY using the provided context.

If the answer is not present in the context, simply say:

"I couldn't find that information in the provided document."

Context:
{context}

Question:
{question}

Answer:
"""
    )