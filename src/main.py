import uuid
from iStrong_agent import get_ai_agent

def main():

    print("Start iStrong Agent")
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