import networkx as nx
from src.models import QuestionNode

def validate_question_graph(question_nodes: list[QuestionNode]):
    G = nx.DiGraph()
    
    # Add nodes and edges
    for node in question_nodes:
        G.add_node(node.node_id, data=node)
        for dep in node.depends_on:
            G.add_edge(dep, node.node_id)
    
    # Check for cycles
    if not nx.is_directed_acyclic_graph(G):
        raise ValueError("Question graph contains cycles")
    
    # Validate dependencies exist
    for node in question_nodes:
        for dep in node.depends_on:
            if dep not in G.nodes:
                raise ValueError(f"Dependency {dep} does not exist in graph")
    
    return True
