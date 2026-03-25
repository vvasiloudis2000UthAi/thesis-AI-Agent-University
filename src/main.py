import uuid
import time
import csv
from langchain_community.callbacks import get_openai_callback
from iStrong_agent import get_ai_agent

def main():
    print("--- Start iStrong Agent (OpenAI Version) ---")

    istrong_agent = get_ai_agent()
    session_id = str(uuid.uuid4())

    print("\nΓειά! Είμαι ο iStrong Agent. Πώς μπορώ να βοηθήσω;")

    while True:
        question = input("\nΕσύ: ")
        if question.lower() in ['exit', 'quit']:
            break
        
        if question.strip():
            try:
                start_time = time.time()
                with get_openai_callback() as cb:
                    response = istrong_agent.invoke(
                        {"input": question},
                        config={"configurable": {"session_id": session_id}}
                    )
                end_time = time.time()
                latency = round(end_time - start_time, 2)

                with open('agent_metrics.csv', mode='a', newline='', encoding='utf-8') as f:
                    writer = csv.writer(f)
                    writer.writerow([question[:30], latency, cb.total_tokens, cb.total_cost])
                
                print(f"\n iStrong Agent: {response['output']}")
                print(f"-- [Metrics] Time: {latency}s | Tokens: {cd.total_tokens} ---")
            except Exception as e:
                print(f"\nΣφάλμα: {e}\n")
        
if __name__ == "__main__":
    main()