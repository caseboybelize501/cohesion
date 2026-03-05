from sentence_transformers import SentenceTransformer
import json

def tag_epistemic_object(epistemic_object: dict):
    # Load model
    model = SentenceTransformer('all-MiniLM-L6-v2')
    
    # Tag claim type
    claim_text = epistemic_object["claim"]
    if "predict" in claim_text.lower() or "forecast" in claim_text.lower():
        epistemic_object["claim_type"] = "prediction"
    elif "should" in claim_text.lower() or "ought" in claim_text.lower():
        epistemic_object["claim_type"] = "value_judgment"
    else:
        epistemic_object["claim_type"] = "fact"
    
    # Tag domain
    domains = ["climate", "health", "economics", "AI", "urban"]
    found_domains = []
    for domain in domains:
        if domain.lower() in claim_text.lower():
            found_domains.append(domain)
    epistemic_object["domain_tags"] = found_domains
    
    # Tag confidence basis
    epistemic_object["confidence_basis"] = "evidence_based"
    
    return epistemic_object
