import pandas as pd
import requests 
from pathlib import Path

URL="https://apidatos.ree.es/es/datos/demanda/evolucion"

tablas=[]
for anio in range(2015,2026):

    parametros = {
        'start_date':f'{anio}-01-01T00:00',
        'end_date':f'{anio}-12-31T23:59',
        'time_trunc':'day',
    }
    respuesta = requests.get(URL,params=parametros,timeout=30)
    respuesta.raise_for_status()
    datos=respuesta.json()
    valores= datos['included'][0]['attributes']['values']
    tabla=pd.DataFrame(valores)
    tablas.append(tabla)
    print(f'{anio}:{len(tabla)} dias')
df=pd.concat(tablas, ignore_index=True)
df['fecha']=(pd.to_datetime(df['datetime'],utc=True).dt.tz_convert('Europe/Madrid').dt.date)
df=df[['fecha','value']].rename(columns={'value':'demanda_MWh'})

Path('data/raw').mkdir(parents=True, exist_ok=True)
df.to_csv('data/raw/demanda_diaria.csv',index=False)

print(f'Descargados {len(df)} dias de datos')

