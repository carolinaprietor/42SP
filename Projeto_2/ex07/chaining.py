## Import libs
import sys
from google import genai
from google.genai import types
import os

## Definição de temp padrão
DEFAULT_TEMPERATURA = 0.9


def request_api(prompt:str, system_instruction:str)-> str:
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    response = client.models.generate_content(
        model = 'gemini-2.0-flash-001',
        contents = prompt,
        config=types.GenerateContentConfig(
            temperature=DEFAULT_TEMPERATURA,
            system_instruction=system_instruction
        )
    )

    return response.text

## main init
def main():

    if len(sys.argv) > 1:
        
        ## Descrição detalhada do produto
        prompt = sys.argv[1] #Define primeiro argumento como prompt
        system_instruction='<instructions>Gere um descritivo detalhado porém sucinta e conciso do objeto, considere algum nível de persuação na resposta, gere com o máximo 30 palavras</instructions>',
        descricao_produto=request_api(prompt,system_instruction)
    
        # Anuncio publicitario
        prompt = descricao_produto,
        system_instruction='<instructions>Converta a descrição do produto informado para uma campanha publicitaria curta porem criativa</instructions> <saida>A saída deve ser única, não deve mostrar opções<format>[Descrição detalhada gerada pelo prompt]</format></saida>',
        anuncio_publicitario = request_api(prompt,system_instruction)

        ## Tradução para ingles

        prompt = anuncio_publicitario,
        system_instruction='<instructions>Traduza a campanha publicitaria para o inglês</instructions>  ',
        tradução = request_api(prompt,system_instruction)
        

        print(descricao_produto,"\n")
        print(anuncio_publicitario,"\n")
        print(tradução,"\n")

    else: 
        print("Não possui argumento")


if __name__ == "__main__":
        main()