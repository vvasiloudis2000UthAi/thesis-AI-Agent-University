import pandas as pd
import urllib
import pyodbc
import os
from sqlalchemy import create_engine
from dotenv import load_dotenv
from pathlib import Path

def azure_upload_csv():

    # Load environment variables from .env file at the project root
    env_path = Path(__file__).parent.parent / '.env'
    load_dotenv(dotenv_path=env_path)

    # Connection with Database Microsoft Azure
    server = os.getenv("AZURE_SERVER")
    database = os.getenv("AZURE_DATABASE")
    username = os.getenv("AZURE_USERNAME")
    password = os.getenv("AZURE_PASSWORD")

    if not all([server, database, username, password]):
        print("ΣΦΑΛΜΑ: Δεν έχουν οριστεί όλες οι απαραίτητες μεταβλητές περιβάλλοντος στο αρχείο .env (AZURE_SERVER, AZURE_DATABASE, etc.).")
        return

    # Load the Dataset
    dataset_path = Path(__file__).parent.parent / "data" / "Final_Dataset_iStrong.csv"
    dataset = str(dataset_path)
    print("Διαβάζω το CSV αρχείο...")
    df = pd.read_csv(dataset)


    df.columns = df.columns.str.lower()
    df = df.loc[:, ~df.columns.duplicated()]

    drivers = [driver for driver in pyodbc.drivers() if 'SQL Server' in driver]
    if not drivers:
        print("ΣΦΑΛΜΑ: Δεν βρέθηκε κανένα ODBC Driver στο σύστημα!")
        return
    
    driver_to_use = drivers[-1] 
    print(f"Βρέθηκε Driver: {driver_to_use}. Συνδέομαι στο Azure SQL...")

    params = urllib.parse.quote_plus(
        f'Driver={{{driver_to_use}}};' 
        f'Server=tcp:{server},1433;'
        f'Database={database};'
        f'Uid={username};'
        f'Pwd={password};'
        f'Encrypt=yes;'
        f'TrustServerCertificate=yes;'
        f'Connection Timeout=60;'
    )
    
    engine = create_engine(f"mssql+pyodbc:///?odbc_connect={params}")

    print("Ανεβάζω τα δεδομένα στο Cloud (Αυτό μπορεί να πάρει 1-2 λεπτά)...")
    df.to_sql('orders', engine, if_exists='replace', index=False)

    print(f"Επιτυχία! Το dataset των {len(df)} γραμμών ανέβηκε τέλεια στο Azure!")

if __name__ == "__main__":
    azure_upload_csv()