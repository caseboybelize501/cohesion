# Collective Intelligence Substrate

The infrastructure that makes a thousand humans and AI agents think together as one coherent mind — and produce insights none of them could reach alone.

## Overview

This project implements the core architecture for coordinating cognition across thousands of humans and AI agents simultaneously on complex problems. It takes a problem statement, decomposes it into a directed question graph, routes subproblems to appropriate minds (human or AI), ingests contributions as structured epistemic objects, runs continuous synthesis to combine partial answers into coherent wholes, detects contradictions and resolves them, and produces emergent answers with full provenance.

## Architecture

- **Question Graph**: Directed acyclic graph of sub-questions with dependency edges
- **Epistemic Object Store**: Structured storage for claims, evidence, confidence scores
- **Synthesis Propagation Engine**: Combines partial answers into coherent higher-level answers
- **Contradiction Detection & Resolution**: Identifies and resolves conflicting contributions
- **Provenance Builder**: Tracks every claim back to its contributors and sources

## Features

- Problem decomposition using LLaMA
- Participant capability matching and routing
- Contribution ingestion with epistemic tagging
- Contradiction detection and resolution protocols
- Progressive synthesis into emergent answers
- Confidence propagation through reasoning chains
- Full provenance tracking
- Real-time visualization of question graph and synthesis state

## Stack

- Backend: FastAPI (Python)
- Frontend: React
- Question Graph: NetworkX + PostgreSQL
- Epistemic Store: PostgreSQL
- Real-time Updates: Redis Pub/Sub
- Synthesis ML: PyTorch + SciPy
- Contradiction Detection: Sentence Transformers + Logic Checker
- AI Agents: LLaMA.cpp

## Getting Started

1. Clone the repository
2. Install dependencies with `pip install -r requirements.txt`
3. Run with `uvicorn src.main:app --host 0.0.0.0 --port 8000`
4. Access the API at http://localhost:8000

## API Endpoints

- POST /api/session/create → Create a new problem session
- GET /api/session/{id}/graph → Get question graph and synthesis state
- POST /api/contribute → Submit an epistemic object
- GET /api/session/{id}/contradictions → View active contradictions
- POST /api/session/{id}/resolve → Resolve a contradiction
- GET /api/session/{id}/answer → Get emergent answer with provenance
- GET /api/session/{id}/stream → Live graph state updates via SSE
- POST /api/agents/register → Register AI agent as contributor
- GET /health → System health check
