import requests
import csv
import time

año = 1990
primero = True

for i in range(33):
    
    url = f"https://opendata.aemet.es/opendata/api/valores/climatologicos/mensualesanuales/datos/anioini/{str(año)}/aniofin/{str(año)}/estacion/3196/?api_key=eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJpZ2xlc2lhcy5tb3VyaW5oby5qb3NlQGdtYWlsLmNvbSIsImp0aSI6IjRmOTEyYTllLWEyZWEtNDM2MS05MTY4LWFlNDg5ZjE0MWUxYSIsImlzcyI6IkFFTUVUIiwiaWF0IjoxNzU1NzcwNzY1LCJ1c2VySWQiOiI0ZjkxMmE5ZS1hMmVhLTQzNjEtOTE2OC1hZTQ4OWYxNDFlMWEiLCJyb2xlIjoiIn0.ZuU1VN6aoo8E7gGKIShdNPh25sH4nCxYomQboR6yFrE"

    response = requests.get(url)

    contenido = response.json()
    print(contenido)

    if contenido['descripcion'] != 'exito':
        print('Limite de peticiones. Esperar un minuto')
        time.sleep(60)
        
        url = f"https://opendata.aemet.es/opendata/api/valores/climatologicos/mensualesanuales/datos/anioini/{str(año)}/aniofin/{str(año)}/estacion/3196/?api_key=eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJpZ2xlc2lhcy5tb3VyaW5oby5qb3NlQGdtYWlsLmNvbSIsImp0aSI6IjRmOTEyYTllLWEyZWEtNDM2MS05MTY4LWFlNDg5ZjE0MWUxYSIsImlzcyI6IkFFTUVUIiwiaWF0IjoxNzU1NzcwNzY1LCJ1c2VySWQiOiI0ZjkxMmE5ZS1hMmVhLTQzNjEtOTE2OC1hZTQ4OWYxNDFlMWEiLCJyb2xlIjoiIn0.ZuU1VN6aoo8E7gGKIShdNPh25sH4nCxYomQboR6yFrE"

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
        pass       
            

