Markdown
# Autonomous AI Agent for Business Automation: Combining RAG and Tool-Use Mechanisms

An enterprise-grade, conversational Artificial Intelligence implementation engineered to bridge the gap between unstructured organizational knowledge bases and structured transactional relational databases. Built on top of the **ReAct (Reasoning and Acting)** framework using the **LangChain** ecosystem, this autonomous customer support agent acts as the smart digital face of **iStrong S.A.**, dynamically resolving complex multi-step user inquiries with zero-hallucination guarantees and stateful contextual awareness.

This repository represents the full practical implementation developed as part of an MSc Thesis in Artificial Intelligence and Applications at the Department of Computer Science and Telecommunications, University of Thessaly.

---

## 🚀 System Architecture Overview

The system bypasses the limitations of rigid decision-tree based chatbots and standalone Large Language Model (LLM) interfaces by utilizing a **Hybrid Reasoning Engine**. It dynamically interleaves linguistic understanding, semantic document search, and structured cloud queries.

+-----------------------------------+
              |      User Message Interface       |
              |          (Streamlit UI)           |
              +-----------------+-----------------+
                                |
                                v
              +-----------------+-----------------+
              |         iStrong AI Agent          |
              |     (ReAct Orchestration)         |
              +-----------------+-----------------+
                                |
      +-------------------------+-------------------------+
      |                                                   |
      v                                                   v
+---------+-----------------------+                 +---------+-----------------------+
|    Structured Tool Pipeline     |                 |   Unstructured Tool Pipeline    |
| (Azure SQL / pyodbc / Metadata) |                 |   (FAISS / OpenAI Embeddings)   |
+---------+-----------------------+                 +---------+-----------------------+
|                                                   |
v                                                   v
+---------+-----------------------+                 +---------+-----------------------+
|  Transactional Cloud Storage    |                 |   Corporate Policy Context      |
|     (orders Relational DB)      |                 |    (Policy_Manual_GR/.pdf)      |
+---------------------------------+                 +---------------------------------+

### Core Architecture Pillars:
1. **The ReAct Pattern:** The system uses an iterative cycle of *Thought -> Action -> Action Input -> Observation -> Thought* to recursively breakdown complex requests. The agent determines whether it needs to query the database, consult corporate policies, or synthesize an answer directly.
2. **Structured Tool Pipeline (SQL Agent):** Connects to a cloud-hosted Microsoft Azure SQL Database instance using an abstracted SQLAlchemy metadata reflection tool layer. It converts natural language text inputs dynamically into precise, context-safe SQL scripts execution commands.
3. **Unstructured Knowledge Pipeline (RAG):** Implements a high-performance Retrieval-Augmented Generation layout. Corporate PDF policy manuals are chunked via character-splitting algorithms, embedded into highly dense vectors via OpenAI neural endpoints, and indexed in-memory using a **FAISS** similarity search engine.

---

## 🛠️ Detailed Ecosystem & Tech Stack Analysis

The implementation utilizes a highly specialized array of open-source frameworks, database connectors, and cloud APIs:

* **LangChain Ecosystem (`langchain`, `langchain-community`, `langchain-openai`):** Used as the core cognitive orchestration layer. It exposes lower-level primitives like `ChatPromptTemplate`, manages multi-hop message context buffers via `RunnableWithMessageHistory`, and provides pre-built abstractions like `create_sql_agent` for safe database tools calling.
* **OpenAI Core Foundation Engine (`gpt-4o-mini`):** Chosen as the main Large Language Model due to its high deterministic token alignment, optimal instruction-following capabilities, low transactional execution costs, and superior text synthesis capabilities.
* **FAISS (Facebook AI Similarity Search - `faiss-cpu`):** A vector library engineered for efficient similarity searching and dense clustering of text embeddings. It performs sub-millisecond nearest-neighbor lookups over high-dimensional spatial contexts.
* **Azure SQL Database & ODBC Pipeline (`pyodbc`, `sqlalchemy`):** High-availability relational database server hosting structural entity maps (`orders` tables). Built using secure transport rules requiring robust encryption handshake signatures (`Encrypt=yes`).
* **Streamlit Web GUI UI (`streamlit`):** Full-stack pythonic frontend layout framework utilized to provide an interactive, state-retaining, lightweight web panel for real-time human-agent dialogue.

---

## 📁 Repository Structure Breakdown

├── src/
│   ├── iStrong_agent.py          # Core brain of the agent (Configures tools, LLM, prompts, and memory structures)
│   ├── gui.py                    # Streamlit interface configuration, custom styling, state and callback management
│   └── azure_connection_data.py  # Data migration script to load and sync datasets to Azure SQL Cloud
├── data/
│   ├── Final_Dataset_iStrong.csv # Source database records (Order IDs, items, tracking, tiers, etc.)
│   ├── agent_metrics.csv         # Automatically generated monitoring logging ledger (Telemetry)
│   ├── Policy_Manual_GR.pdf      # Greek corporate rules on warranties, refunds, returns and shipping
│   ├── Policy_Manual_EN.pdf      # English translation of the corporate policy manual
│   └── system_prompt.txt         # Master system prompt containing the operational rules and guardrails
├── .env.example                  # Template configuration file for structure blueprinting (Safe for Git)
├── .gitignore                    # Tracking exclusion matrix blocking credentials leakages
└── requirements.txt              # Absolute python pin-dependencies configuration manifest

---

## 🔒 Security & Environment Variables Management

Following production-grade industry standards and secure software development lifecycle guidelines, **sensitive credentials are completely decoupled from the codebase**. 

### The Exclusions Architecture (`.gitignore`)
The actual `.env` file containing functional cloud administrative passwords and private OpenAI cryptographic keys is explicitly declared within the `.gitignore` matrix file. This preventive configuration permanently ensures that production secrets are restricted locally on the developer workstation and are **never tracked, staged, or leaked into public or private Git commits**.

### How to Setup the Environment Context via Template
To provision the deployment pipeline without exposing private data keys, a boilerplate configuration map named `.env.example` is committed to the repository root. Anyone deploying this system must manually execute the following configuration mapping sequence:

1. Locate the secure structural template map `.env.example` in the project root directory.
2. Create a duplicated local instance of this file and rename it exactly to `.env`.
3. Open the newly created `.env` file and populate the empty value fields with your own valid corporate database paths and OpenAI developer key bindings as described below.

---

## 🛡️ Advanced Guardrails & Operational Directives

The operational boundaries of the agent are defined inside `data/system_prompt.txt` using absolute constraint guardrails:

* **Database Authority:** The agent is explicitly prohibited from blindly believing user claims regarding order status or dates. It enforces a strict rule: *If a claim is not reflected in the Azure SQL result matrix, it does not exist.* This completely eliminates social engineering vector injections.
* **The 10-Day Registration Rule:** Specifically addresses hardware warranties for brands like DELL. The agent pulls the `purchase_date` from SQL and dynamically calculates intervals against separate records to determine if a product registration happened within the mandatory 10-day window.
* **Strict Language Mirroring:** Dynamically auto-detects the user's conversational language. It translates all structural database returns (e.g. converting a database string item from "Smartphone" to "Έξυπνο Τηλέφωνο") to match the user's language natively.
* **Personalization and Redirection Guardrails:** Automatically identifies user profile metrics like `customer_tier`. Premium or VIP tiers trigger premium contextual gratitude markers dynamically. Non-corporate topics (e.g., general chit-chat, jokes, weather) are rejected by a redirection fallback guardrail.

---

## ⚙️ Installation & Deployment Guide

Follow these configuration steps to spin up the full-stack environment on your local development workstation.

### 1. Clone & Initialize Virtual Environment
Open your terminal window inside the target deployment repository directory and execute:
```bash
# Clone the repository (or navigate to its root folder)
cd istrong-ai-agent-thesis

# Spin up an isolated Python virtual environment context
python -m venv venv

# Activate the isolated virtual environment context
# On macOS/Linux:
source venv/bin/activate
# On Windows PowerShell:
.\venv\Scripts\Activate.ps1

