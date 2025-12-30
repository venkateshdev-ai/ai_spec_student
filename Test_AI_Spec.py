import json
import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

SPEC_PROMPT = PromptTemplate.from_template("""
You are a Product Owner AI assistant.
Generate a short product specification for: {topic}

Return ONLY valid JSON with keys:
- title
- problem
- solution
- success_metrics
""")

def generate_spec(topic: str):
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    response = llm.invoke(SPEC_PROMPT.format(topic=topic)).content.strip()

    try:
        return json.loads(response)
    except:
        # Fallback: extract JSON object if extra text is added
        start, end = response.find("{"), response.rfind("}")
        if start != -1 and end != -1 and end > start:
            return json.loads(response[start:end+1])
        return {"error": "Invalid JSON returned", "raw_output": response}

if __name__ == "__main__":
    if not os.getenv("OPENAI_API_KEY"):
        print("Error: OPENAI_API_KEY is not set")
        raise SystemExit(1)

    topic = input("Enter spec topic: ").strip()
    spec = generate_spec(topic)

    print("\nGenerated Product Spec:\n")
    print(json.dumps(spec, indent=2, ensure_ascii=False))
