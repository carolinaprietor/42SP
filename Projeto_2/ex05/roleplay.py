## Import libs
import sys
from google import genai
from google.genai import types
import os

## Definição de temp padrão
DEFAULT_TEMPERATURA = 0.9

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
                system_instruction='<instructions>Você é um consultor de viagens especialista especialista em destinos variados, você deve retornar ao usuário os 5 atrações mais polulares entre turistas daquele destino</instructions> \
                    <example><entrada> Paris </entrada> \
                    <saida> 1. Torre Eiffel \
                    2. Museu do Louvre \
                    3. Catedral de Notre-Dame \
                    4. Arco do Triunfo \
                    5. Basílica de Sacré-Cœur</saida>',
            )
        )
        print(response.text)

    else: 
        print("Não possui argumento")


if __name__ == "__main__":
        main()