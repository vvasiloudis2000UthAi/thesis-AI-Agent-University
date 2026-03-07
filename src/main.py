from iStrong_agent import get_ai_agent

def main():

    print("Start iStrong Agent")
    istrong_agent = get_ai_agent()

    print("\n" + "#"*10)
    print("Γειά! Είμαι ο iStrong Agent.Πως μπορώ να βοηθήσω;")
    print("\n" + "#"*10)

    while True:
        question = input("Εσύ:")
        if question.lower() in ['exit', 'quit']:
            break
        elif question.strip():
            try:
                response = istrong_agent.invoke({"input": question})
                print(f"\n iStrong Agent: {response['output']}\n")
            except Exception as e:
                print(f"\n Σφάλμα: {e}\n")

if __name__ == "__main__":
    main()