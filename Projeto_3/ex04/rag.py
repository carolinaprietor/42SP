import sys
import torch
from sentence_transformers import SentenceTransformer
from google import genai
from google.genai import types
import os
import pickle

## Definição de temp padrão
DEFAULT_TEMPERATURA = 0.9

## Definições de funções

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



# Declaração de Variavies
TOP = 3
frases = []
contexto = []

#Definição do modelo de embedding
model = SentenceTransformer('sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2')


def main():

    if len(sys.argv) > 1:
        
        #Embedding no input do usuário
        embeddings_input = model.encode(sys.argv[1])

        #Avalia se Embeddings já estão criados

        if not os.path.exists('embeddings.pkl'):
            frases = [...] # lista de linhas do arquivo
            with open('ex04/orbit_motordrones.txt', 'r') as f:
                for row in f:
                    frases.append(row.strip())
            embeddings = model.encode(frases)    
            
            with open('embeddings.pkl', 'wb') as f:
                pickle.dump({'texts': frases, 'embeddings': embeddings}, f)
        else:
            with open('embeddings.pkl', 'rb') as f:
                data = pickle.load(f)
                frases = data['texts']
                embeddings = data['embeddings']
          

        # Compara embedding de entrada e do usuário e retorna top 3
        similaridades = model.similarity(embeddings_input, embeddings)
        score, posicao = torch.topk(similaridades, TOP)

        # Converte para lista
        score = score.tolist()
        posicao = posicao.tolist()

        print(f"---- Linhas relevantes recuperadas: ----")

        # Converte para lista e apresenta mensagem no prompt
        for i in range(TOP):
            index = posicao[0][i]
            # Apresenta mensagens
            print(f"{frases[index]}")
            contexto.append(frases[index])


        #Chamada de API AI
        prompt = sys.argv[1]
        system_instruction=(f"""<instrucoes>Você é um assistente responsável por responder perguntas sobre a empresa Orbit Motordrones,
                                para isso, você deve utilizar o contexto <context> {contexto}</context>, com isso vc deve responder a pergunta<prompt>{prompt}</prompt> de forma simples e direta</instrucoes>
                                <instrucoes> Não responda perguntas que não são relacionadas ao contexto da empresa/negocio</instrucoes>"""),
        saida=request_api(prompt,system_instruction)
        print(f"R: {saida}")


    else:
        print("Sem argumento")





if __name__ == "__main__":
    main()