from langchain_core.messages import HumanMessage
from core.llm import llm


def generate_answer(question):
    response = llm.invoke([
        HumanMessage(content=question)
    ])
    return response.content
