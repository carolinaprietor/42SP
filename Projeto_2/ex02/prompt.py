
## Import libs
import sys
from google import genai
from google.genai import types
import os

## Definição de temp padrão
default_temperatura = 0.9

## main

def main():

    if len(sys.argv) > 1:
        
        prompt = sys.argv[1] #Define primeiro argumento como prompt
        
        if len(sys.argv) > 2:
            temperatura = sys.argv[2] #Define segundo argumento como temperatura
        else:
            temperatura = default_temperatura #Define temperatura como default se usuário não envia
    
        client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
        response = client.models.generate_content(
            model = 'gemini-2.0-flash-001',
            contents = prompt,
            config=types.GenerateContentConfig(
                temperature=temperatura
            )
        )
        print(response.text)

    else: 
        print("Não possui argumento")


if __name__ == "__main__":
        main()