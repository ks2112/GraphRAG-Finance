from Graph.Retrieval import retriever
from Guardrails.guardrail import input_guardrails, output_guardrails
from LLM.llm import get_llm, prompt_builder


llm = get_llm()

def graphrag_pipeline(question):
    try:
        if not input_guardrails(question):
            return "Invalid or Unsafe Query"

        context = retriever(question)

        prompt = prompt_builder(question, context)

        response = llm.invoke(prompt)

        answer = response.text

        if not output_guardrails(answer):
            return "Unable to fetch data"

        return answer
    except Exception:
        answer = "Sorry, I'm having trouble answering right now."
        return answer