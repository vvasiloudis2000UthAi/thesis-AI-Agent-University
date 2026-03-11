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
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace

chat_history = ChatMessageHistory()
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
        raise ValueError("Error: The Driver couldn't find in your operation system!")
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
        f'KeepAlive=yes;'
        f'MultiSubnetFailover=yes;'
    )

    db_uri = f"mssql+pyodbc:///?odbc_connect={parameters}"
    return SQLDatabase.from_uri(db_uri)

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
        "Χρησιμοποίησε αυτό για ερωτήσεις σχετικά με την πολιτική επιστροφών, εγγυήσεις, μεταφορικά ή ειδικές ρήτρες της iStrong S.A."
    )

def get_system_prompt():

    prompt_path = Path(__file__).parent.parent / "data" / "system_prompt.txt"
    with open(prompt_path, "r", encoding="UTF-8") as f:
        return f.read()
    
def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = ChatMessageHistory()
    return store[session_id]


def get_ai_agent(model_choice="OpenAI"):
    
    db = setup_database_tool()
    rag_tools = [get_retrieve_tools()]
    system_instruction = get_system_prompt()

    prompt = ChatPromptTemplate.from_messages([
        ("system", system_instruction),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
    ])

    if model_choice == "Mistral":
        repo_id = "mistralai/Mistral-7B-Instruct-v0.3"
        agent_type = "tool-calling-agent"
    elif model_choice == "Llama":
        repo_id = "meta-llama/Meta-Llama-3-8B-Instruct"
        agent_type = "tool-calling-agent"
    else:
        llm = ChatOpenAI(
        api_key = os.getenv("OPENAI_API_KEY"),
        model = os.getenv("OPENAI_DEPLOYMENT_NAME"),
        temperature = 0.1
        )

        return build_runnable_agent(llm, db, rag_tools, prompt, "openai-tools")
    
    llm_engine = HuggingFaceEndpoint(
        repo_id=repo_id,
        task="text-generation",
        max_new_tokens=512,
        huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_API_TOKEN"),
        temperature=0.1
    )

    llm = ChatHuggingFace(llm=llm_engine)
    return build_runnable_agent(llm, db, rag_tools, prompt, agent_type)

def build_runnable_agent(llm, db, rag_tools, prompt, agent_type):

    agent_executor = create_sql_agent(
        llm=llm, db=db, 
        extra_tools=rag_tools, 
        agent_type=agent_type, 
        prompt=prompt,
        verbose=True
    )

    return RunnableWithMessageHistory(agent_executor, get_session_history, input_messages_key="input", history_messages_key="chat_history")
