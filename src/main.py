from fastapi import FastAPI, HTTPException
from src.models import ProblemSession, ContributionRequest, SessionId, ContradictionReport
from src.decomposer.question_decomposer import decompose_problem
from src.routing.contribution_router import route_question
from src.ingestion.contribution_ingester import ingest_contribution
from src.contradiction.detector import detect_contradictions
from src.synthesis.global_propagator import propagate_synthesis
from src.provenance.provenance_builder import build_provenance
from src.visualization.graph_state_broadcaster import broadcast_graph_update
import uuid

class CollectiveIntelligenceSubstrate:
    def __init__(self):
        self.sessions = {}
        self.contributions = {}
        self.contradictions = {}

app = FastAPI(title="Collective Intelligence Substrate")
substrate = CollectiveIntelligenceSubstrate()

@app.post("/api/session/create")
def create_session(problem: str, domain: str, duration_hours: int):
    session_id = str(uuid.uuid4())
    question_graph = decompose_problem(problem, domain)
    substrate.sessions[session_id] = {
        "problem": problem,
        "domain": domain,
        "duration_hours": duration_hours,
        "question_graph": question_graph,
        "status": "active"
    }
    return {"session_id": session_id}

@app.get("/api/session/{session_id}/graph")
def get_session_graph(session_id: str):
    if session_id not in substrate.sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    return substrate.sessions[session_id]["question_graph"]

@app.post("/api/contribute")
def contribute(contribution_request: ContributionRequest):
    node_id = contribution_request.node_id
    contributor_id = contribution_request.contributor_id
    epistemic_object = contribution_request.epistemic_object
    
    # Ingest contribution
    ingest_contribution(node_id, contributor_id, epistemic_object)
    
    # Detect contradictions
    contradictions = detect_contradictions(node_id, epistemic_object)
    if contradictions:
        substrate.contradictions[node_id] = contradictions
        
    # Propagate synthesis
    propagate_synthesis(node_id)
    
    # Broadcast graph update
    broadcast_graph_update(session_id, node_id)
    
    return {"status": "success", "contradictions_detected": len(contradictions) > 0}

@app.get("/api/session/{session_id}/contradictions")
def get_contradictions(session_id: str):
    if session_id not in substrate.sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    return substrate.contradictions

@app.post("/api/session/{session_id}/resolve")
def resolve_contradiction(session_id: str, contradiction_id: str):
    # Placeholder for resolution logic
    pass

@app.get("/api/session/{session_id}/answer")
def get_emergent_answer(session_id: str):
    if session_id not in substrate.sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    return build_provenance(session_id)

@app.get("/api/session/{session_id}/stream")
def stream_graph_updates(session_id: str):
    # Placeholder for SSE streaming
    pass

@app.post("/api/agents/register")
def register_agent(agent_info: dict):
    # Placeholder for agent registration
    return {"status": "registered"}

@app.get("/health")
def health_check():
    return {
        "sessions_active": len(substrate.sessions),
        "contributions_today": len(substrate.contributions),
        "queue_depth": 0
    }
