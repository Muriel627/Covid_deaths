import pandas as pd
from sqlalchemy import create_engine
import os

def upload_to_db():
    connection_string = "mssql+pyodbc://LAPTOP-IMRL5HBS/Covid_deaths?driver=ODBC+Driver+17+for+SQL+Server&trusted_connection=yes&TrustServerCertificate=yes"
    engine = create_engine(connection_string)
    print("Iniciando carga a SQL server")
    df_deaths = pd.read_excel(os.path.join('..', 'data_raw', 'CovidDeaths.xlsx'))
    print("Tabla Staging_Deaths cargada.")

if __name__ == "__main__":
    upload_to_db()