from llama_cpp import Llama
from src.models import SynthesisResult

class LocalSynthesizer:
    def __init__(self):
        self.llm = Llama(model_path="./models/llama-2-7b-chat.Q4_K_M.gguf")
    
    def synthesize_contributions(self, question_text: str, contributions: list, contradictions: list):
        prompt = f"Synthesize these contributions into a coherent answer to the question.\nQuestion: {question_text}.\nContributions (sorted by confidence): {contributions}.\nContradictions flagged: {contradictions}.\nSynthesize a composite answer:\nReturn JSON: {{ \"answer\": string, \"confidence\": 0-1,\n\"key_claims\": [{{ \"claim\", \"contributor_ids\", \"evidence_strength\" }}, ...],\n\"unresolved_tensions\": [string],\n\"assumptions_inherited\": [string],\n\"confidence_basis\": string }}"
        
        response = self.llm(prompt, max_tokens=1024, temperature=0.3)
        return response
