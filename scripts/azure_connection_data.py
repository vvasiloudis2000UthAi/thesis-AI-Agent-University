import pandas as pd
import urllib
import pyodbc
from sqlalchemy import create_engine

def azure_upload_csv():

    # Connection with Database Microsoft Azure
    server = "istrong-thesis-server-2026.database.windows.net"
    database = "istrong-db"
    username = "istrongadmin"
    password = "admin2026@@@"

    # Load the Dataset
    dataset = r'E:\Thesis\thesis-AI-Agent-University\data\Final_Dataset_iStrong.csv'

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
        f'Connection Timeout=30;'
    )
    
    engine = create_engine(f"mssql+pyodbc:///?odbc_connect={params}")

    print("Ανεβάζω τα δεδομένα στο Cloud (Αυτό μπορεί να πάρει 1-2 λεπτά)...")
    df.to_sql('orders', engine, if_exists='replace', index=False)

    print(f"Επιτυχία! Το dataset των {len(df)} γραμμών ανέβηκε τέλεια στο Azure!")

if __name__ == "__main__":
    azure_upload_csv()