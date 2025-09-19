import sys
import torch
from sentence_transformers import SentenceTransformer

frases = [
    "O cachorro correu pelo parque atrás da bola azul.",
    "Ontem a bolsa de valores fechou em queda após anúncio do governo.",
    "O vulcão entrou em erupção, iluminando o céu noturno com lava.",
    "Aprender programação em Python pode abrir muitas portas no mercado de trabalho.",
    "O café recém-moído tem um aroma que desperta memórias da infância.",
    "Cientistas descobriram uma nova espécie de peixe em águas profundas.",
    "A final da Copa foi decidida nos pênaltis, com muita emoção na torcida.",
    "O conceito de buracos negros desafia nossa compreensão do espaço-tempo.",
    "O artista usou realidade aumentada para criar uma exposição interativa.",
    "A meditação diária ajuda a reduzir o estresse e aumentar a concentração."
]

# Variavies
top = 0

def main():

    if len(sys.argv) > 1:
        model = SentenceTransformer('sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2')
        # Chamada de embedding para frases e input do usuário
        embeddings = model.encode(frases)
        embeddings_input = model.encode(sys.argv[1])

        # Compara embedding de entrada e do usuário e retorna top 3
        top = 3
        similaridades = model.similarity(embeddings_input, embeddings)
        score, posicao = torch.topk(similaridades, top)

        print(score, "\n")

        print(posicao, "\n")

        # Converte para lista
        score = score.tolist()
        posicao = posicao.tolist()

        # Converte para lista e apresenta mensagem no prompt
        for i in range(top):
            value = score[0][i]
            index = posicao[0][i]
            # Apresenta mensagens
            print(f"{frases[index]} (score {value:.4f})")
    else:
        print("Sem argumento")



if __name__ == "__main__":
    main()