import json
from llama_cpp import Llama
from src.models import QuestionNode

def decompose_problem(problem: str, domain: str):
    llm = Llama(model_path="./models/llama-2-7b-chat.Q4_K_M.gguf")
    prompt = f"Decompose this complex problem into a structured question graph.\nProblem: {problem}. Domain: {domain}.\nGenerate sub-questions such that:\n- Each sub-question is independently answerable\n- Answers to sub-questions logically entail an answer to the parent\n- The full graph is a DAG (no circular dependencies)\n- Leaf questions require only empirical evidence, not further decomposition\nReturn JSON: {{ \"questions\": [{{ \"id\", \"text\", \"type\", \"depends_on\":[\"id\"],\n\"domain_tags\", \"ideal_contributor_type\", \"complexity\": 1-5 }}] }}"
    
    response = llm(prompt, max_tokens=2048, temperature=0.5)
    result = json.loads(response['choices'][0]['text'])
    
    question_nodes = []
    for q in result["questions"]:
        node = QuestionNode(
            node_id=q["id"],
            question_text=q["text"],
            question_type=q["type"],
            depends_on=q["depends_on"],
            required_for=[],
            domain_tags=q["domain_tags"],
            ideal_contributor_type=q["ideal_contributor_type"],
            estimated_complexity=q["complexity"],
            status="open",
            answer=None,
            confidence=None
        )
        question_nodes.append(node)
    
    return question_nodes
