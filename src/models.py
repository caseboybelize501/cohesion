from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import uuid

class QuestionNode(BaseModel):
    node_id: str = str(uuid.uuid4())
    question_text: str
    question_type: str  # empirical|normative|strategic|predictive|definitional
    depends_on: List[str]
    required_for: List[str]
    domain_tags: List[str]
    ideal_contributor_type: str  # human_expert|ai_agent|hybrid|crowd
    estimated_complexity: int  # 1-5
    status: str  # open|in_progress|answered|synthesized|contradicted
    answer: Optional[Dict] = None
    confidence: Optional[float] = None

class EpistemicObject(BaseModel):
    contribution_id: str = str(uuid.uuid4())
    node_id: str
    contributor_id: str
    contributor_type: str  # human|ai_agent
    claim: str
    claim_type: str  # fact|inference|hypothesis|value_judgment|prediction
    evidence: List[Dict]
    reasoning_chain: List[str]
    confidence: float  # 0-1
    assumptions: List[str]
    contradicts: List[str]
    supports: List[str]
    submitted_at: str

class SynthesisResult(BaseModel):
    answer: str
    confidence: float
    key_claims: List[Dict]
    unresolved_tensions: List[str]
    assumptions_inherited: List[str]
    confidence_basis: str

class ContradictionReport(BaseModel):
    pair: List[str]
    type: str  # DIRECT|PARTIAL|EVIDENTIAL
    severity: str  # low|medium|high
    resolution_options: List[str]

class ContributionRequest(BaseModel):
    node_id: str
    contributor_id: str
    epistemic_object: EpistemicObject

class SessionId(BaseModel):
    session_id: str
