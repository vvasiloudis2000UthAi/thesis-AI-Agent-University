import streamlit as st
import uuid
import time
import csv
import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path
from iStrong_agent import get_ai_agent
from langchain_community.callbacks import get_openai_callback


st.set_page_config(page_title="iStrong AI Agent Dashboard", layout="wide")
data_dir = Path(__file__).parent.parent / "data"
metrics_csv = data_dir / "agent_metrics.csv"
latency_img = data_dir / "latency_plot.png"
tokens_img = data_dir / "tokens_plot.png"

def initialize_session():
    if "session_id" not in st.session_state:
        st.session_state.session_id = str(uuid.uuid4())
    if "agent" not in st.session_state:
        st.session_state.agent = get_ai_agent()
    if "messages" not in st.session_state:
        st.session_state.messages = []

def log_metrics(question, latency, tokens, cost):
    file_exists = metrics_csv.exists()
    with open(metrics_csv, mode='a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(['Question', 'Latency', 'Tokens', 'Cost'])
        writer.writerow([question[:30], latency, tokens, cost])

def generate_matplotlib_plots(df):
    """Δημιουργία των επαγγελματικών γραφημάτων με Matplotlib"""
    plt.style.use('ggplot')
    
    fig1, ax1 = plt.subplots(figsize=(10, 5))
    ax1.plot(df.index + 1, df['Latency'], marker='o', color='#4e79a7', linewidth=2)
    ax1.set_title('System Response Time (Latency)', fontsize=14, fontweight='bold')
    ax1.set_xlabel('Interaction Number', fontsize=12)
    ax1.set_ylabel('Seconds', fontsize=12)
    plt.tight_layout()
    fig1.savefig(latency_img)
    plt.close(fig1)

    fig2, ax2 = plt.subplots(figsize=(10, 5))
    ax2.bar(df.index + 1, df['Tokens'], color='#e15759', alpha=0.8)
    ax2.set_title('Token Consumption per Request', fontsize=14, fontweight='bold')
    ax2.set_xlabel('Interaction Number', fontsize=12)
    ax2.set_ylabel('Total Tokens', fontsize=12)
    plt.tight_layout()
    fig2.savefig(tokens_img)
    plt.close(fig2)

def render_sidebar_stats():
    st.subheader("📊 Performance Analytics")
    if metrics_csv.exists():
        df = pd.read_csv(metrics_csv)
        
        if latency_img.exists():
            st.image(str(latency_img), use_container_width=True)
        if tokens_img.exists():
            st.image(str(tokens_img), use_container_width=True)
        
        c1, c2 = st.columns(2)
        c1.metric("Avg Latency", f"{df['Latency'].mean():.2f}s")
        c2.metric("Total Cost", f"€{df['Cost'].sum():.4f}")

        st.subheader("📝 Interaction Log")
        # Display the dataframe with logs, making it scrollable
        st.dataframe(df)
    else:
        st.info("Start a conversation to see analytics.")

def handle_chat_logic():
    st.subheader("💬 iStrong Support Chat")
    
    chat_container = st.container(height=550)
    with chat_container:
        for msg in st.session_state.messages:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])

    if prompt := st.chat_input("Πώς μπορώ να βοηθήσω;"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        st.rerun()

    if st.session_state.messages and st.session_state.messages[-1]["role"] == "user":
        user_prompt = st.session_state.messages[-1]["content"]
        with st.spinner("Analyzing queries..."):
            start_time = time.time()
            with get_openai_callback() as cb:
                response = st.session_state.agent.invoke(
                    {"input": user_prompt}, 
                    config={"configurable": {"session_id": st.session_state.session_id}}
                )
            latency = round(time.time() - start_time, 2)
            
            log_metrics(user_prompt, latency, cb.total_tokens, cb.total_cost)
            df = pd.read_csv(metrics_csv)
            generate_matplotlib_plots(df)

            st.session_state.messages.append({"role": "assistant", "content": response["output"]})
            st.rerun()

def main():
    initialize_session()
    st.title("🤖 iStrong S.A. - Intelligent AI Agent")
    
    chat_col, stats_col = st.columns([1.6, 1])
    with chat_col:
        handle_chat_logic()
    with stats_col:
        render_sidebar_stats()

if __name__ == "__main__":
    main()