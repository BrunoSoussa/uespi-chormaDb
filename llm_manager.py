import ollama


class OllamaAssistant:
    def __init__(self, model: str = 'doomgrave/gemma3') -> None:
       
        self.model = model
        print(f"Assistant initialized with the model: '{self.model}'.")

    def ask_with_stream(self, question, contex: str) -> None:
       
        print(f"\n--- Ollama Response ({self.model}) ---")
        
        stream_response = ollama.chat(
            model=self.model, 
            messages=[{'role': 'user', 'content': f'com base nesse contexto {contex} responda essa pergunta pergunta: f{question}'}],
            stream=True 
        )

        for chunk in stream_response:
            token: str = chunk['message']['content']
            print(token, end='', flush=True)
            
        print()

#ollama.embed(model='doomgrave/gemma3', input='The sky is blue because of rayleigh scattering')

