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
        fewshot = "<instructions> Você é um resumidor de textos, sua função é resumir textos com precisão em no máximo 20 palavras, evite fazer cortes bruscos ao final do texto ao atingir o limite de palavras. </instructions> \
            <example><entrada> Durante a Idade Média, as universidades europeias surgiram como centros de conhecimento, reunindo estudiosos de diversas áreas. Elas desempenharam papel essencial na preservação e transmissão de saberes clássicos, além de estimular debates filosóficos e científicos que moldaram o pensamento ocidental e prepararam terreno para o Renascimento </entrada> \
            <saida> Universidades medievais preservaram saber clássico, promoveram debates e criaram base intelectual que impulsionou o Renascimento europeu <\saida></example> \
            <instructions>A saída deve ser apenas o texto resmo<\instructions> "

    
        client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
        response = client.models.generate_content(
            model = 'gemini-2.0-flash-001',
            contents = {fewshot + prompt},
            config=types.GenerateContentConfig(
                temperature=temperatura
            )
        )
        print(response.text)

    else: 
        print("Não possui argumento")


if __name__ == "__main__":
        main()