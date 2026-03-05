from llama_cpp import Llama

class ArbitrationAgent:
    def __init__(self):
        self.llm = Llama(model_path="./models/llama-2-7b-chat.Q4_K_M.gguf")
    
    def arbitrate(self, contradiction_report):
        prompt = f"Two contributors have made contradictory claims on this question.\nQuestion: {contradiction_report.pair[0]}\nClaim A: {contradiction_report.pair[1]}\nArbitrate. Return JSON: {{ \"verdict\": \"a\"|\"b\"|\"both_partially\"|\"unresolvable\",\n\"rationale\": string, \"surviving_claim\": string|null,\n\"evidence_gap_identified\": string|null,\n\"confidence\": 0-1 }}"
        
        response = self.llm(prompt, max_tokens=512, temperature=0.1)
        return response
