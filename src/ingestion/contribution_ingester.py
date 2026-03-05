from src.models import EpistemicObject, ContributionRequest
from src.ingestion.epistemic_tagger import tag_epistemic_object
import uuid

def ingest_contribution(node_id: str, contributor_id: str, epistemic_object: dict):
    # Validate structure
    if not all(k in epistemic_object for k in ["claim", "evidence", "confidence"]):
        raise ValueError("Invalid epistemic object structure")
    
    # Tag the object
    tagged_object = tag_epistemic_object(epistemic_object)
    
    # Add metadata
    tagged_object["contribution_id"] = str(uuid.uuid4())
    tagged_object["node_id"] = node_id
    tagged_object["contributor_id"] = contributor_id
    tagged_object["submitted_at"] = "2030-01-01T00:00:00Z"
    
    # Store in database (placeholder)
    print(f"Ingested contribution for node {node_id}")
    return tagged_object
