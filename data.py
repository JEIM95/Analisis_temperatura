import requests
import csv
import time
import dotenv
import os

API_KEY = os.getenv('API_KEY')
dotenv.load_dotenv()

año = 1990
primero = True

initial_year = 1990 
final_year = 2022 
station = 3196 


for year in range(initial_year, final_year + 1):
    
    url = f"https://opendata.aemet.es/opendata/api/valores/climatologicos/mensualesanuales/datos/anioini/{year}/aniofin/{year}/estacion/{station}/?api_key={API_KEY}"

    response = requests.get(url)

    contenido = response.json()
    print(contenido)

    if contenido['descripcion'] != 'exito':
        print('Limite de peticiones. Esperar un minuto')
        time.sleep(60)
        
        url = f"https://opendata.aemet.es/opendata/api/valores/climatologicos/mensualesanuales/datos/anioini/{year}/aniofin/{year}/estacion/3196/?api_key={API_KEY}"

        response = requests.get(url)

        contenido = response.json()
        print(contenido)


    año = año + 1
    
    csv_url = contenido['datos']
    csv_response = requests.get(csv_url)
    csv_data = csv_response.json()

    try:
        if primero == True:
            encabezado = []
            encabezado = list(csv_data[0].keys())
            primero = False

        with open("temperatura_aemet.csv", "a", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=encabezado)
            writer.writeheader()
            writer.writerows(csv_data)

    except ValueError:
        print('Más opciones de las necesarias inicialmente')
        pass       
            

