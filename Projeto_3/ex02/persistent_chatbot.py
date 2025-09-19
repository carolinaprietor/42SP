## Import libs
import sys
from google import genai
from google.genai import types
import os
from datetime import datetime
from typing import List
from typing import Optional
from sqlalchemy import ForeignKey, create_engine, select
from sqlalchemy import String, Integer, DateTime, Text, desc, func
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import Mapped, Session
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

## Definição de temp padrão da AI
DEFAULT_TEMPERATURA = 1.0

## Declarando .db

Base = declarative_base()

class Message(Base):
    __tablename__ = "messages"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    role: Mapped[str] = mapped_column(String(10), nullable=False) # 'user' or 'assistant'
    content: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

class Summary(Base):
    __tablename__ = "summaries"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


########## Criar funções

def inserir_interacao(session: Session, prompt_content: str, response_content: str) -> None:
    print("Estou inserindo interação")

    new_prompt = Message(role = "user", content = prompt_content) ## classe Message indica qual tabela estou enviando
    new_response = Message(role = "assistant", content = response_content)

    session.add_all([new_prompt, new_response])
    session.commit()

    ###### inserir_interacao(session, prompt, saida)

def inserir_resumo(session: Session, summary_content: str) -> None:
    print("Estou inserindo resumo")

    new_summary = Summary(content = summary_content)

    session.add(new_summary)
    session.commit()

    ###### inserir_resumo(session, resumo)

def obter_mensagens(session: Session, n_mensagens: int) -> str:
    print("Estou obtendo mensagem")
    select_mensagens=select(Message.id, Message.content, Message.role).order_by(desc(Message.id)).limit(n_mensagens)
    mensagens=session.execute(select_mensagens).all()
    return mensagens
    ###### obter_mensagens(session, n_mensagens)

def obter_resumos(session: Session, n_resumos: int) -> str:
    print("Estou obtendo resumo")
    select_resumos=select(Summary.id, Summary.content).order_by(desc(Summary.id)).limit(n_resumos)
    resumos=session.execute(select_resumos).all()
    return resumos
    ###### obter_resumos(session, n_resumos)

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
    prompt=""

    #Criação do banco e sessão   
    engine = create_engine("sqlite:///../chatbot.db")
    Base.metadata.create_all(engine)
    session=Session(engine)
        
    ##Loop de interções até bye

    while prompt.lower() != "bye":

        ## Descrição detalhada do produto
        prompt = input('Q: ') #Define input como prompt
        if (prompt.lower() == "bye"):
            break
        
        #Obter logs
        short_mem=obter_mensagens(session, 10) 
        print("Memoria curta:",short_mem)
        long_mem=obter_resumos(session, 10)


        #Chamada de API AI
        system_instruction=(f"""<instrucoes>Você é um chatbot responsável por responder sobre temas diversos,
                             você deve considerar sempre o contexto das últimas interações e dos ultimos
                             resumos com o usuário.<\instrucoes><interações>{short_mem}<\interações> <resumo>{long_mem}<\resumo> """),
        saida=request_api(prompt,system_instruction)
        print(f"R: {saida}")


        ## Inserindo dados no db ##
        
        inserir_interacao(session, prompt, saida)

        ##Implementando contador para resumos
        query_contador=select(func.count()).select_from(Message)
        contador = session.execute(query_contador).scalar()
        print(contador)

        if contador % 10 == 0:
        
        #Chamada de API resumo
            print("Estou criando um resumo")
            short_mem_resum=obter_mensagens(session, 10) 

            system_instruction=(f"Você é uma IA que cria um resumo das últimas 10 interações de um chatbot, esse resumo é responsável por ser uma memória de contexto para a IA responder as próximas perguntas do usuário <interações>{short_mem_resum}<\interações> "),
            resumo=request_api(prompt,system_instruction)

            inserir_resumo(session, resumo)

if __name__ == "__main__":
        main()