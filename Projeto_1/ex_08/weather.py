import sys
import requests

def coordenadas(cidade: str):
 
  api_retorno = requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={cidade}&count=1")
  return api_retorno.json()

def temperatura(latitude, longitude):

  api_temp = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m")
  return api_temp.json()

if len(sys.argv) > 1:  
  name = sys.argv[1] #armazena o resultado na var name
  coord = coordenadas(name)
  
  if "results" in coord and len(coord["results"]) > 0:
    json_result = coord["results"][0]

    latitude = json_result["latitude"] #define o valor de lat encontrado na variavel
    longitude = json_result["longitude"] #define o valor de long encontrado na variavel
    nome_cidade = json_result["name"] #define o nome da cidade encontrado na variavel
    pais = json_result["country"] #define o país encontrado na variavel

    temp = temperatura(latitude, longitude) #utiliza os valores encontrados para chamar a API
    temperatura_result = temp["current"]["temperature_2m"] #define a temperatura encontrado na variavel
    
    
    print(f"Current temperature in {nome_cidade}, {pais} is {temperatura_result} °C")

  else:
    print("Não foi possível encontrar a cidade.")
else:
  print("Não possui argumento")

