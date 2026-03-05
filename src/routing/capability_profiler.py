from typing import Dict, List

class CapabilityProfiler:
    def __init__(self):
        self.human_profiles = {}
        self.ai_profiles = {}
    
    def profile_human(self, human_id: str, skills: List[str], expertise_level: int):
        self.human_profiles[human_id] = {
            "skills": skills,
            "expertise_level": expertise_level
        }
    
    def profile_ai_agent(self, agent_id: str, capabilities: List[str], reliability_score: float):
        self.ai_profiles[agent_id] = {
            "capabilities": capabilities,
            "reliability_score": reliability_score
        }
    
    def match_contributor(self, question_node, available_contributors):
        # Simple scoring logic
        best_match = None
        highest_score = 0
        
        for contributor in available_contributors:
            score = self._calculate_match_score(contributor, question_node)
            if score > highest_score:
                highest_score = score
                best_match = contributor
        
        return best_match
    
    def _calculate_match_score(self, contributor, question_node):
        # Placeholder for actual matching logic
        return 0.5
