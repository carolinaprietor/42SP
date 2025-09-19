## Import libs
import sys
from google import genai
from google.genai import types
import os

## Definição de temp padrão
DEFAULT_TEMPERATURA = 1.0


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

    ##Inicia variables
    interacoes_list=[]
    prompt=""

    ##Loop de interções até bye

    while prompt.lower() != "bye":

        ## Descrição detalhada do produto
        prompt = input('Q: ') #Define input como prompt
        if (prompt.lower() == "bye"):
            break
        
        system_instruction=(f"Você é um chatbot responsável por responder sobre temas diversos, você deve considerar sempre o contexto das últimas 5 interações enviado a seguir: {interacoes_list} "),
        saida=request_api(prompt,system_instruction)
        print(f"R: {saida}")

        interacoes_list.append({"user": prompt, "assistant": saida })     
        
        if len(interacoes_list) > 5:
            del interacoes_list[0] 
            print(f"Delete primeira interação")

        
        print(interacoes_list)   


if __name__ == "__main__":
        main()