from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_openai import OpenAIEmbeddings
import os
from dotenv import load_dotenv


load_dotenv()



def get_llm():
    llm = ChatOpenAI(
        model = "gpt-4o-mini",
        temperature=0,
        max_retries=2,
        timeout=10,
        api_key=os.getenv("OPENAI_API_KEY")
    )
    return llm

def prompt_builder(query, docs):
    template = """
    You are a highly accurate assistant.
    
    Use only the context provided belowe to answer the question.
    if the answer is not in the context, say "I don't know.
    
    Context:
    {context)
    
    Question:
    {question}
    """

    prompt = PromptTemplate(
        input_variables=["context", "question"],
        template=template
    )

    context = "\n\n".join([doc.page_content for doc in docs])

    return prompt.format(
        context = context,
        question = query
    )


def embeddings():
    embedding = OpenAIEmbeddings()
    return embedding