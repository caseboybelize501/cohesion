import React, { useState } from 'react';

const ContributionConsole = ({ nodeId }) => {
    const [claim, setClaim] = useState('');
    const [evidence, setEvidence] = useState('');
    
    const handleSubmit = (e) => {
        e.preventDefault();
        // Submit contribution
        fetch('/api/contribute', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                node_id: nodeId,
                contributor_id: 'user-123',
                epistemic_object: {
                    claim,
                    evidence: [{ source: evidence, description: '', strength: 'moderate' }],
                    confidence: 0.7,
                    reasoning_chain: ['Initial analysis'],
                    assumptions: []
                }
            })
        });
    };
    
    return (
        <div>
            <h2>Contribute to Question</h2>
            <form onSubmit={handleSubmit}>
                <textarea value={claim} onChange={(e) => setClaim(e.target.value)} placeholder="Your claim" />
                <input type="text" value={evidence} onChange={(e) => setEvidence(e.target.value)} placeholder="Evidence source" />
                <button type="submit">Submit Contribution</button>
            </form>
        </div>
    );
};

export default ContributionConsole;
