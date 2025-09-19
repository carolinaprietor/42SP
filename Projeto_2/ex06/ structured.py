## Import libs
import sys
from google import genai
from google.genai import types
import os
from pydantic import BaseModel

## Definição de temp padrão
DEFAULT_TEMPERATURA = 0.9

## Definição de classes

class User(BaseModel):
    nome: str
    idade: int
    profissao: str
    cidade: str
    

## main init
def main():

    if len(sys.argv) > 1:
        
        prompt = sys.argv[1] #Define primeiro argumento como prompt
        temperatura = DEFAULT_TEMPERATURA #Define temperatura default
            
        client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
        response = client.models.generate_content(
            model = 'gemini-2.0-flash-001',
            contents = {prompt},
            config=types.GenerateContentConfig(
                temperature=temperatura,
                system_instruction='<instructions>Extraia as informações do texto de acordo com a classe especificada, você deve responder apenas informações sobre pessoas, caso o input seja relacionado a outro assunto sua saida deve ser <saida>Favor inserir um texto sobre pessoa<\saida> caso contrário sua saida deve ser <saida><format>JSON ESPERADO PELA FUNÇÃO class User</format></saida></instructions>',
                response_mime_type='application/json',
                response_schema= User,
            )
        )
        print(response.text)

    else: 
        print("Não possui argumento")


if __name__ == "__main__":
        main()