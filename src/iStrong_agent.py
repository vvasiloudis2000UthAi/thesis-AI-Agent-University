import os
import urllib
import pyodbc
import glob
from pathlib import Path
from dotenv import load_dotenv
from langchain_community.utilities import SQLDatabase
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.agent_toolkits import create_sql_agent
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.tools.retriever import create_retriever_tool
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

store = {}

def setup_database_tool():
    env_path = Path(__file__).parent.parent / '.env'
    load_dotenv(dotenv_path=env_path)
    
    server = os.getenv("AZURE_SERVER")
    database = os.getenv("AZURE_DATABASE")
    username = os.getenv("AZURE_USERNAME")
    password = os.getenv("AZURE_PASSWORD")

    drivers = [driver for driver in pyodbc.drivers() if 'SQL Server' in driver]
    if not drivers:
        raise ValueError("Error: SQL Server Driver not found!")
    driver_to_use = drivers[-1]

    parameters = urllib.parse.quote_plus(
        f'Driver={{{driver_to_use}}};' 
        f'Server=tcp:{server},1433;'
        f'Database={database};'
        f'Uid={username};'
        f'Pwd={password};'
        f'Encrypt=yes;'
        f'TrustServerCertificate=yes;'
        f'Connection Timeout=60;'
    )

    db_uri = f"mssql+pyodbc:///?odbc_connect={parameters}"
    return SQLDatabase.from_uri(db_uri, include_tables=['orders'], sample_rows_in_table_info=3)

def get_retrieve_tools():
    pdf_files = glob.glob(str(Path(__file__).parent.parent / "data" / "*.pdf"))
    documents = []
    for pdf in pdf_files:
        loader = PyPDFLoader(pdf)
        documents.extend(loader.load())

    text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    docs = text_splitter.split_documents(documents)

    embeddings = OpenAIEmbeddings(api_key=os.getenv("OPENAI_API_KEY"))
    vectorstore = FAISS.from_documents(docs, embeddings)

    return create_retriever_tool(
        vectorstore.as_retriever(),
        "istrong_policy_search",
        "Χρησιμοποίησε αυτό για ερωτήσεις σχετικά με την πολιτική επιστροφών, εγγυήσεις ή μεταφορικά της iStrong S.A."
    )

def get_system_prompt():
    prompt_path = Path(__file__).parent.parent / "data" / "system_prompt.txt"
    with open(prompt_path, "r", encoding="UTF-8") as f:
        return f.read()

def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = ChatMessageHistory()
    return store[session_id]

def get_ai_agent():
    db = setup_database_tool()
    rag_tool = get_retrieve_tools()
    system_instruction = get_system_prompt()

    llm = ChatOpenAI(
        api_key=os.getenv("OPENAI_API_KEY"),
        model=os.getenv("OPENAI_DEPLOYMENT_NAME"),
        temperature=0.1
    )

    prompt = ChatPromptTemplate.from_messages([
        ("system", "{system_custom_instructions}"), 
        MessagesPlaceholder(variable_name="chat_history"),
        ("system", "Strictly respond in the same language as the user's input."),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}")
    ])

    agent_executor = create_sql_agent(
        llm=llm, 
        db=db, 
        extra_tools=[rag_tool], 
        agent_type="openai-tools", 
        prompt=prompt.partial(system_custom_instructions=system_instruction),
        verbose=True,
        handle_parsing_errors=True
    )

    return RunnableWithMessageHistory(
        agent_executor, 
        get_session_history, 
        input_messages_key="input", 
        history_messages_key="chat_history"
    )