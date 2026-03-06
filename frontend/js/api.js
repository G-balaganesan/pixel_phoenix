// API Helper Functions

const API_BASE_URL = 'http://localhost:5000/api';

async function apiCall(endpoint, method = 'GET', data = null) {
    const options = {
        method,
        headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${localStorage.getItem('token')}`
        }
    };
    
    if (data) {
        options.body = JSON.stringify(data);
    }
    
    try {
        const response = await fetch(`${API_BASE_URL}${endpoint}`, options);
        return await response.json();
    } catch (error) {
        console.error('API error:', error);
        throw error;
    }
}

// Commander Panel Functions
document.getElementById('initiateDefense')?.addEventListener('click', async () => {
    const result = await apiCall('/commander/initiate-defense', 'POST', {});
    console.log('Defense initiated:', result);
});

document.getElementById('analyzeThreats')?.addEventListener('click', async () => {
    const result = await apiCall('/threat/analyze', 'POST', {});
    console.log('Threats analyzed:', result);
});

document.getElementById('generateReport')?.addEventListener('click', async () => {
    const result = await apiCall('/commander/report', 'GET');
    console.log('Report generated:', result);
});
