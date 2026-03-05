import React, { useEffect, useState } from 'react';

const ContradictionFeed = ({ sessionId }) => {
    const [contradictions, setContradictions] = useState([]);
    
    useEffect(() => {
        fetch(`/api/session/${sessionId}/contradictions`)
            .then(res => res.json())
            .then(data => setContradictions(data));
    }, [sessionId]);
    
    return (
        <div>
            <h2>Active Contradictions</h2>
            {contradictions.map((c, i) => (
                <div key={i}>
                    <p>{c.pair.join(' vs ')}</p>
                    <p>Type: {c.type}</p>
                </div>
            ))}
        </div>
    );
};

export default ContradictionFeed;
