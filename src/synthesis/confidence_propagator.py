def propagate_confidence(node):
    # Get child confidences
    child_confidences = [child.confidence for child in node.depends_on_nodes if child.confidence is not None]
    
    # Get evidence weights
    evidence_weights = [c.evidence_strength for c in node.contributions if hasattr(c, 'evidence_strength')]
    
    # Get contributor reliability scores
    reliability_scores = [c.reliability_score for c in node.contributions if hasattr(c, 'reliability_score')]
    
    # Calculate new confidence
    if child_confidences:
        weakest_link = min(child_confidences)
        evidence_weight = sum(evidence_weights) / len(evidence_weights) if evidence_weights else 0
        reliability_weight = sum(reliability_scores) / len(reliability_scores) if reliability_scores else 0
        
        node.confidence = (weakest_link * 0.4) + (evidence_weight * 0.35) + (reliability_weight * 0.25)
    
    return node.confidence
