import uuid
import time
import csv
import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path
from iStrong_agent import get_ai_agent
from langchain_community.callbacks import get_openai_callback

def update_live_plots(csv_path, output_dir):
    """Διαβάζει το CSV και ενημερώνει τα plots στο φάκελο data"""
    try:
        df = pd.read_csv(csv_path)
        if df.empty: return

        plt.style.use('ggplot')

        plt.figure(figsize=(8, 4))
        plt.plot(df.index, df['Latency'], marker='o', color='#4e79a7', linewidth=2)
        plt.title('Live Latency Monitor (sec)')
        plt.grid(True, linestyle='--', alpha=0.6)
        plt.tight_layout()
        plt.savefig(output_dir / 'latency_plot.png')
        plt.close()

        plt.figure(figsize=(8, 4))
        plt.bar(df.index, df['Tokens'], color='#e15759', alpha=0.8)
        plt.title('Live Token Usage')
        plt.tight_layout()
        plt.savefig(output_dir / 'tokens_plot.png')
        plt.close()
        
    except Exception as e:
        print(f"Plotting Error: {e}")

def main():
    print("--- Start iStrong Agent (OpenAI Version) ---")

    data_dir = Path(__file__).parent.parent / "data"
    metrics_csv = data_dir / "agent_metrics.csv"
    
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
                
                latency = round(time.time() - start_time, 2)

                file_exists = metrics_csv.exists()
                with open(metrics_csv, mode='a', newline='', encoding='utf-8') as f:
                    writer = csv.writer(f)
                    if not file_exists:
                        writer.writerow(['Question', 'Latency', 'Tokens', 'Cost'])
                    writer.writerow([question[:30], latency, cb.total_tokens, cb.total_cost])

                update_live_plots(metrics_csv, data_dir)

                print(f"\niStrong Agent: {response['output']}")
                print(f"--- [Metrics Saved & Plots Updated in /data] ---")

            except Exception as e:
                print(f"\nΣφάλμα: {e}\n")

if __name__ == "__main__":
    main()