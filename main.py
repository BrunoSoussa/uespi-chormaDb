
from db import ChromaDBManager as MainDb
from typing import List
from llm_manager import OllamaAssistant
if __name__ == "__main__":
    
  
    db = MainDb()

    texts_file_1: List[str] = [
        "A inteligencia artificial transforma a tecnologia", 
        "modelos de linguagem compreendem programação de maneira legal, "
        "pois eles aprendem a partir de uma grande quantidade de dados, incluindo código-fonte,"
        " o que lhes permite entender e gerar código de forma eficaz." 
    ]

    texts_file_2: List[str] = [
        "Entrar na universidade estadual é facil, dificil é sair ",
        "Cara a uespi ensina bem mas faltam professores"
    ]

    db.save_texts(texts_file_1, "technology.txt")
    db.save_texts(texts_file_2, "uespi.txt")

   
    general_search = db.search("Como é o ensino na uespi?", n_results=3)
    print(general_search) 

   
    filtered_search = db.search("Como as máquinas aprendem?", n_results=1, file_filter="technology.txt")
    print(filtered_search)

    assistant = OllamaAssistant(model='doomgrave/gemma3')
    user_question: str = input('sua pergunta ?')
    
    assistant.ask_with_stream(user_question, contex=general_search['documents'][0][0])

    