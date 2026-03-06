// Dashboard Script

async function initDashboard() {
    try {
        const response = await fetch('/api/threat/overview', {
            headers: {
                'Authorization': `Bearer ${localStorage.getItem('token')}`
            }
        });
        
        if (response.ok) {
            const data = await response.json();
            document.getElementById('threatCount').textContent = data.threatCount || 0;
            document.getElementById('riskLevel').textContent = data.riskLevel || 'Low';
        }
    } catch (error) {
        console.error('Dashboard error:', error);
    }
}

document.addEventListener('DOMContentLoaded', initDashboard);
