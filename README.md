# Autonomous AI Agent for Business Automation: Combining RAG and Tool-Use Mechanisms

An enterprise-grade, conversational Artificial Intelligence implementation engineered to bridge the gap between unstructured organizational knowledge bases and structured transactional relational databases. Built on top of the **ReAct (Reasoning and Acting)** framework using the **LangChain** ecosystem, this autonomous customer support agent acts as the smart digital face of **iStrong S.A.**, dynamically resolving complex multi-step user inquiries with zero-hallucination guarantees and stateful contextual awareness.

This repository represents the full practical implementation developed as part of an MSc Thesis in Artificial Intelligence and Applications at the Department of Computer Science and Telecommunications, University of Thessaly.

---

## 📋 What the Application Does

The application serves as an automated corporate customer support system for **iStrong S.A.** Unlike traditional rule-based chatbots, it can understand complex, natural language questions and automatically decide how to fetch information to answer them. 

### Key Capabilities:
* **Structured Data Queries (SQL Engine):** The agent automatically connects to a relational database, converts human text into real SQL commands, and checks order parameters (e.g., matching names, checking emails, pulling tracking details, and determining purchase dates).
* **Unstructured Policy Search (RAG Engine):** It performs semantic search over corporate PDF policy documents to answer complex questions regarding product returns, warranty durations, hygiene rules, and corporate exceptions.
* **Hybrid Multi-Hop Reasoning:** It can combine both data sources in a single conversation. For example, if a customer asks if they can return an item, the agent will:
  1. Query the SQL Database to find the purchase date, product category, and customer tier.
  2. Perform a RAG search on the corporate manuals to check the return rules for that specific item category and customer status.
  3. Formulate a precise, customized response based strictly on both records.
* **Empirical Analytics Dashboard:** While running, the application tracks performance data in real-time, logging latency, token counts, and financial API costs to generate dynamic graphs directly on the user interface.

---

## 🚀 System Architecture Overview

The system utilizes a **Hybrid Reasoning Engine** to dynamically interleave linguistic understanding, semantic document search, and structured cloud queries.

```text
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

```text

---

## 🛠️ Detailed Ecosystem & Tech Stack Analysis

The implementation utilizes a highly specialized array of open-source frameworks, database connectors, and cloud APIs:
* **LangChain Ecosystem (langchain, langchain-community, langchain-openai):**Used as the core cognitive orchestration layer. It exposes lower-level primitives like ChatPromptTemplate, manages multi-hop message context buffers via RunnableWithMessageHistory, and provides pre-built abstractions like create_sql_agent for safe database tools calling.
* **OpenAI Core Foundation Engine (gpt-4o-mini):** Chosen as the main Large Language Model due to its high deterministic token alignment, optimal instruction-following capabilities, low transactional execution costs, and superior text synthesis capabilities.
* **FAISS (Facebook AI Similarity Search - faiss-cpu):** A vector library engineered for efficient similarity searching and dense clustering of text embeddings. It performs sub-millisecond nearest-neighbor lookups over high-dimensional spatial contexts.
**=

### Core Architecture Pillars:

1. **The ReAct Pattern:** The system uses an iterative cycle of *Thought -> Action -> Action Input -> Observation -> Thought* to recursively breakdown complex requests. The agent determines whether it needs to query the database, consult corporate policies, or synthesize an answer directly.
2. **Structured Tool Pipeline (SQL Agent):** Connects to a cloud-hosted Microsoft Azure SQL Database instance using an abstracted SQLAlchemy metadata reflection tool layer. It converts natural language text inputs dynamically into precise, context-safe SQL scripts execution commands.
3. **Unstructured Knowledge Pipeline (RAG):** Implements a high-performance Retrieval-Augmented Generation layout. Corporate PDF policy manuals are chunked via character-splitting algorithms, embedded into highly dense vectors via OpenAI neural endpoints, and indexed in-memory using a **FAISS** similarity search engine.
* **Azure SQL Database & ODBC Pipeline (pyodbc, sqlalchemy):** High-availability relational database server hosting structural entity maps (orders tables). Built using secure transport rules requiring robust encryption handshake signatures (Encrypt=yes).
* **Streamlit Web GUI UI (streamlit):** Full-stack pythonic frontend layout framework utilized to provide an interactive, state-retaining, lightweight web panel for real-time human-agent.

## 🔒 Security & Environment Variables Management

ollowing production-grade industry standards and secure software development lifecycle guidelines, sensitive credentials are completely decoupled from the codebase.

**The Exclusions Architecture (.gitignore)**
The actual .env file containing functional cloud administrative passwords and private OpenAI cryptographic keys is explicitly declared within the .gitignore matrix file. This preventive configuration permanently ensures that production secrets are restricted locally on the developer workstation and are never tracked, staged, or leaked into public or private Git commits.

**How to Setup the Environment Context via Template**
To provision the deployment pipeline without exposing private data keys, a boilerplate configuration map named .env.example is committed to the repository root. Anyone deploying this system must manually execute the following configuration mapping sequence:
1. Locate the secure structural template map .env.example in the project root directory.
2. Create a duplicated local instance of this file and rename it exactly to .env.
3. Open the newly created .env file and populate the empty value fields with your own valid corporate database paths and OpenAI developer key bindings as described below.

## 🛡️ Advanced Guardrails & Operational Directives

The operational boundaries of the agent are defined inside data/system_prompt.txt using absolute constraint guardrails:
* **Database Authority:** The agent is explicitly prohibited from blindly believing user claims regarding order status or dates. It enforces a strict rule: If a claim is not reflected in the Azure SQL result matrix, it does not exist. This completely eliminates social engineering vector injections.
* **The 10-Day Registration Rule:**Specifically addresses hardware warranties for brands like DELL. The agent pulls the purchase_date from SQL and dynamically calculates intervals against separate records to determine if a product registration happened within the mandatory 10-day window.
* **Strict Language Mirroring:**Dynamically auto-detects the user's conversational language. It translates all structural database returns (e.g. converting a database string item from "Smartphone" to "Έξυπνο Τηλέφωνο") to match the user's language natively.
* **Personalization and Redirection Guardrails:** Automatically identifies user profile metrics like customer_tier. Premium or VIP tiers trigger premium contextual gratitude markers dynamically. Non-corporate topics (e.g., general chit-chat, jokes, weather) are rejected by a redirection fallback guardrail.

## ⚙️ Installation & Deployment Guide (How to Run the App)

Follow these configuration steps to spin up the full-stack environment on your local development workstation.

## 1. Clone & Initialize Virtual Environment

Open your terminal window inside the target deployment repository directory and execute:

# Navigate to your project folder
cd istrong-ai-agent-thesis

# Spin up an isolated Python virtual environment context
python -m venv venv

# Activate the isolated virtual environment context
# On macOS/Linux:
source venv/bin/activate
# On Windows PowerShell:
.\venv\Scripts\Activate.ps1

## 2. Install Project Dependencies

Install all structural project package dependencies pinned inside the manifest file:
pip install --upgrade pip
pip install -r requirements.txt

## 3. Provision Environment Variables (.env)

Generate your structural local configuration environment by duplicating the tracking template:
cp .env.example .env

Now, open the newly created .env file using your preferred editor and substitute the placeholders with your active infrastructure definitions:

########## AZURE-DATABASE CONFIGURATION ##########
AZURE_SERVER=your-thesis-server-name.database.windows.net
AZURE_DATABASE=istrong-db
AZURE_USERNAME=your_azure_admin_username
AZURE_PASSWORD=your_secure_azure_password

########## OPENAI-API CONFIGURATION ##########
OPENAI_API_KEY=sk-proj-yourActualSecretOpenAiDeveloperApiKeyHere...
OPENAI_DEPLOYMENT_NAME=gpt-4o-mini

## 4. Execute Cloud Database Migration

Before starting the interface panel, migrate your offline comma-separated structural data array dataset into the live cloud relational Azure container by executing:

python src/azure_connection_data.py

Verification check: A confirmation string stating CSV data migrated successfully to Azure SQL database! will print to the terminal console.

## 5. Running the Application via Streamlit

Launch the full conversational interface dashboard pipeline using the Streamlit execution engine command wrapper:
streamlit run src/gui.py

This automatically boots a local network port worker interface server instance (usually mapped on http://localhost:8501) and pops open the application directly inside your default system web browser.

## 📊 Performance Telemetry & Empirical Results

Every operational interaction handled by the application interface triggers an autonomous metric capture sequence monitored via LangChain's native callback counters (get_openai_callback()). These records are compiled locally inside data/agent_metrics.csv to establish continuous performance auditing across three critical vectors:

## 1. Execution Latency Curves
* **Guardrail & Immediate Declines:** Standard inquiries regarding non-corporate topics (e.g., casual conversation, weather queries) trigger execution short-circuit pathways, resolving instantly in ~1.5 to 3.0 seconds.
* **Multi-Hop Hybrid Operations:** Complex semantic operations requiring sequential Azure SQL queries, table reflections, and high-density vector document indexing (RAG) complete their full cognitive cycles in ~8.0 to 15.0 seconds.

## 2. Token Allocation Profiles
* Context windows are heavily governed by the detailed constraints of the master system prompt (~1,500 system tokens baseline overhead).
* Standard interactions maintain a low footprint of ~2,000 tokens.
* Complex recursive hybrid prompts containing extracted SQL row context plus multiple vector chunks retrieved from the PDF manual scale up to ~15,000 to 17,000 tokens per completion sequence.

## 3. Cost Accounting Telemetry
Using the gpt-4o-mini API endpoint yields exceptional commercial sustainability:
* Simple conversational turns baseline at a negligible cost of $0.0002.
* Maximum resource-heavy iterations involving multi-page text matching and extensive token processing peak out at approximately $0.0018 per fully resolved response sequence.

## Dynamic Analytical Dashboards
The user interface automatically processes the accumulated data from data/agent_metrics.csv through a Matplotlib backend engine. Each conversational interaction dynamically redraws and updates two custom charts on the sidebar:
* **Latency Trend Tracking (latency_plot.png):** Chronologically monitors processing times across interactions to detect any infrastructure bottlenecks.
* **Token Distribution Metrics (tokens_plot.png):** Visually breaks down prompt token overhead against response token growth, providing complete data visibility over token usage.