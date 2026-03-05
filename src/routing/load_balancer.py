import random
from typing import List

class LoadBalancer:
    def __init__(self):
        self.agents = []
    
    def add_agent(self, agent_id: str):
        self.agents.append(agent_id)
    
    def get_next_agent(self) -> str:
        if not self.agents:
            raise Exception("No agents available")
        return random.choice(self.agents)
    
    def distribute_work(self, tasks: List[str]) -> dict:
        distribution = {}
        for task in tasks:
            agent = self.get_next_agent()
            if agent not in distribution:
                distribution[agent] = []
            distribution[agent].append(task)
        return distribution
