from llama_cpp import Llama

class LLaMAService:
    def __init__(self, model_path: str):
        self.model = Llama(model_path=model_path)
    
    def generate(self, prompt: str, max_tokens: int = 512, temperature: float = 0.1):
        response = self.model(prompt, max_tokens=max_tokens, temperature=temperature)
        return response['choices'][0]['text']
