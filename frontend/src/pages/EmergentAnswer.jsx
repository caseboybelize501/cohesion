import React, { useEffect, useState } from 'react';

const EmergentAnswer = ({ sessionId }) => {
    const [answer, setAnswer] = useState(null);
    
    useEffect(() => {
        fetch(`/api/session/${sessionId}/answer`)
            .then(res => res.json())
            .then(data => setAnswer(data));
    }, [sessionId]);
    
    if (!answer) return <div>Loading...</div>;
    
    return (
        <div>
            <h1>Emergent Answer</h1>
            <p>{answer.emergent_answer}</p>
            <div dangerouslySetInnerHTML={{ __html: answer.provenance_graph }} />
        </div>
    );
};

export default EmergentAnswer;
