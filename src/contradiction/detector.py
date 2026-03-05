from sentence_transformers import SentenceTransformer
import chromadb
from src.models import EpistemicObject, ContradictionReport

class ContradictionDetector:
    def __init__(self):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.chroma_client = chromadb.Client()
        self.collection = self.chroma_client.get_or_create_collection("epistemic_objects")
    
    def detect_contradictions(self, node_id: str, new_object: EpistemicObject):
        # Embed the new claim
        new_embedding = self.model.encode([new_object.claim])
        
        # Search for similar claims in collection
        results = self.collection.query(
            query_embeddings=new_embedding,
            n_results=5
        )
        
        contradictions = []
        for i, result in enumerate(results["ids"][0]):
            existing_claim = self.collection.get(ids=[result])
            similarity = self._calculate_similarity(new_object.claim, existing_claim["documents"][0])
            
            if similarity > 0.75:
                # Check semantic opposition
                is_opposite = self._check_semantic_opposition(new_object.claim, existing_claim["documents"][0])
                if is_opposite:
                    contradiction = ContradictionReport(
                        pair=[new_object.contribution_id, result],
                        type="DIRECT",
                        severity="high",
                        resolution_options=["evidence_challenge", "bayesian_update", "arbitration"]
                    )
                    contradictions.append(contradiction)
        
        return contradictions
    
    def _calculate_similarity(self, claim1: str, claim2: str):
        embedding1 = self.model.encode([claim1])
        embedding2 = self.model.encode([claim2])
        return cosine_similarity(embedding1, embedding2)[0][0]
    
    def _check_semantic_opposition(self, claim1: str, claim2: str):
        # Placeholder for logic to detect semantic opposition
        return False
