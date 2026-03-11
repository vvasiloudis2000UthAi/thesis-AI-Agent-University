import uuid
from iStrong_agent import get_ai_agent


def select_llm_model():

    print("\n" + "#"*10)
    print("LLM Models")
    print("1. OpenAI (GPT-4o-mini)")
    print("2. Mistral (7B-v0.3)")
    print("3. Llama 3 (8B)")
    print("\n" + "#"*10)

    choice = input("Chose the llm model (1-3) [Default 1]:")

    mapping = {
        "1": "OpenAI",
        "2": "Mistral",
        "3": "Llama"
    }

    return mapping.get(choice, "OpenAI")

def main():

    print("Start iStrong Agent")

    select_llm_model = select_llm_model()
    istrong_agent = get_ai_agent()
    session_id = str(uuid.uuid4())

    print("\n" + "#"*10)
    print("Γειά! Είμαι ο iStrong Agent.Πως μπορώ να βοηθήσω;")
    print("\n" + "#"*10)

    while True:
        question = input("Εσύ:")
        if question.lower() in ['exit', 'quit']:
            break
        elif question.strip():

            try:
                response = istrong_agent.invoke({"input": question}, config={"configurable": {"session_id": session_id}})
                print(f"\n iStrong Agent: {response['output']}\n")
            except Exception as e:
                print(f"\n Error: {e}\n")

if __name__ == "__main__":
    main()