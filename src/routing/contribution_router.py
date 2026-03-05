from src.routing.capability_profiler import CapabilityProfiler
from src.models import QuestionNode

class ContributionRouter:
    def __init__(self):
        self.profiler = CapabilityProfiler()
        
    def route_question(self, question_node: QuestionNode, available_contributors):
        # Route based on ideal contributor type
        if question_node.ideal_contributor_type == "human_expert":
            return self._route_to_human(question_node, available_contributors)
        elif question_node.ideal_contributor_type == "ai_agent":
            return self._route_to_ai(question_node, available_contributors)
        else:
            return self._route_to_hybrid(question_node, available_contributors)
    
    def _route_to_human(self, question_node: QuestionNode, available_contributors):
        # Filter for human experts
        human_contributors = [c for c in available_contributors if c["type"] == "human"]
        return self.profiler.match_contributor(question_node, human_contributors)
    
    def _route_to_ai(self, question_node: QuestionNode, available_contributors):
        # Filter for AI agents
        ai_contributors = [c for c in available_contributors if c["type"] == "ai"]
        return self.profiler.match_contributor(question_node, ai_contributors)
    
    def _route_to_hybrid(self, question_node: QuestionNode, available_contributors):
        # Route to best of both
        return self.profiler.match_contributor(question_node, available_contributors)
