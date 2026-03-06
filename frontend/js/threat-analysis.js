// Threat Analysis Script

async function loadThreats() {
    try {
        const response = await fetch('/api/threat/list', {
            headers: {
                'Authorization': `Bearer ${localStorage.getItem('token')}`
            }
        });
        
        if (response.ok) {
            const threats = await response.json();
            displayThreats(threats);
        }
    } catch (error) {
        console.error('Threat loading error:', error);
    }
}

function displayThreats(threats) {
    const threatList = document.getElementById('threatList');
    threatList.innerHTML = '';
    
    threats.forEach(threat => {
        const threatElement = document.createElement('div');
        threatElement.className = 'threat-item';
        threatElement.innerHTML = `
            <h3>${threat.name}</h3>
            <p>Severity: ${threat.severity}</p>
            <p>Status: ${threat.status}</p>
        `;
        threatList.appendChild(threatElement);
    });
}

document.addEventListener('DOMContentLoaded', loadThreats);
