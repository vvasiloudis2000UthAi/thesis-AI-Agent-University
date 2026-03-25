import pandas as pd
import matplotlib.pyplot as plt

def generate_thesis_plots():
    try:

        df = pd.read_csv('agent_metrics.csv', names=['Question', 'Latency', 'Tokens', 'Cost'])

        plt.figure(figsize=(10, 5))
        plt.plot(df['Question'], df['Latency'], marker='o', linestyle='-', color='b')
        plt.xticks(rotation=45, ha='right')
        plt.ylabel('Response Time (seconds)')
        plt.title('Agent Latency per Query')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig('latency_plot.png')

        plt.figure(figsize=(10, 5))
        plt.bar(df['Question'], df['Tokens'], color='orange')
        plt.xticks(rotation=45, ha='right')
        plt.ylabel('Total Tokens')
        plt.title('Token Usage per Interaction')
        plt.tight_layout()
        plt.savefig('token_plot.png')

    except FileNotFoundError:
        print("Not Found the agent_metrics.csv")


if __name__ == "__main__":
    generate_thesis_plots()