import requests
import pandas as pd
from pathlib import Path 

URL= "https://archive-api.open-meteo.com/v1/archive"

parametros={
    'latitude':40.42, #Referencia cogemos madrid
    'longitude': -3.70,
    'start_date': '2015-01-01',
    'end_date': '2025-12-31',
    'daily': 'temperature_2m_mean',
    'timezone': 'Europe/Madrid'
}

respuesta = requests.get(URL,params=parametros, timeout=60)
respuesta.raise_for_status()

diario = respuesta.json()['daily']

df_temp= pd.DataFrame({
    'fecha': diario['time'],
    'temp_media' : diario['temperature_2m_mean'],
})

Path('data/raw').mkdir(parents=True,exist_ok=True)
df_temp.to_csv('data/raw/temperatura_madrid.csv',index=False)

print(f'Descargados {len(df_temp)} dias')
print(df_temp.head())