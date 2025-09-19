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
        fewshot = "Você é um tradutor de termos técnicos de informática, considere isso para responder apenas as saídas das entradas enviadas, seguindo o exemplo: <entrada> IA <saída> Inteligência Artificial <entrada> CPU <saida> Unidade Central de Processamento <entrada> FIREwall <saida> sistema de segurança de rede <entrada>"
      
    
        client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
        response = client.models.generate_content(
            model = 'gemini-2.0-flash-001',
            contents = {fewshot + prompt + "<saida>"},
            config=types.GenerateContentConfig(
                temperature=temperatura
            )
        )
        print(response.text)

    else: 
        print("Não possui argumento")


if __name__ == "__main__":
        main()