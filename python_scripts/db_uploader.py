import pandas as pd
from sqlalchemy import create_engine
import os

def upload_to_db():
    connection_string = "mssql+pyodbc://LAPTOP-IMRL5HBS/Covid_deaths?driver=ODBC+Driver+17+for+SQL+Server&trusted_connection=yes&TrustServerCertificate=yes"
    engine = create_engine(connection_string)
    print("Iniciando carga a SQL server")
    df_deaths = pd.read_excel(os.path.join('..', 'data_raw', 'CovidDeaths.xlsx'))
    df_deaths.to_sql('Staging_Deaths', con = engine, if_exists = 'replace', index = False)
    print("Tabla Staging_Deaths cargada.")

    df_vaccinations = pd.read_excel(os.path.join('..', 'data_raw', 'CovidVaccinations.xlsx'))
    df_vaccinations.to_sql('Staging_Vaccinations', con = engine, if_exists = 'replace', index = False)
    print("Tabla Staging_Vaccinations cargada.")
if __name__ == "__main__":
    upload_to_db()