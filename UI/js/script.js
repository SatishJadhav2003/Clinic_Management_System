// ==================== COMMON FUNCTIONS ====================

// Check if user is logged in and redirect if not
function checkLogin(requiredRole = null) {
    const user = localStorage.getItem('user');

    if (!user) {
        window.location.href = 'login.html';
        return;
    }

    const userData = JSON.parse(user);
    document.getElementById('username').textContent = `Welcome, ${userData.name}!`;

    // Check if user has required role
    if (requiredRole && userData.role !== requiredRole) {
        alert('You do not have access to this page');
        window.location.href = 'index.html';
    }
}

// Logout function
async function logout() {
    try {
        await fetch('http://localhost:5000/logout', {
            method: 'POST',
            credentials: 'include'
        });

        localStorage.removeItem('user');
        window.location.href = 'index.html';
    } catch (error) {
        console.error('Logout error:', error);
        // Force logout even if API call fails
        localStorage.removeItem('user');
        window.location.href = 'index.html';
    }
}

// Helper function to format date
function formatDate(dateString) {
    const options = { year: 'numeric', month: 'short', day: 'numeric' };
    return new Date(dateString).toLocaleDateString('en-US', options);
}

// Helper function to format datetime
function formatDateTime(dateString) {
    const options = { year: 'numeric', month: 'short', day: 'numeric', hour: '2-digit', minute: '2-digit' };
    return new Date(dateString).toLocaleDateString('en-US', options);
}

// Show notification
function showNotification(message, type = 'info') {
    // Create notification element
    const notification = document.createElement('div');
    notification.className = `notification ${type}`;
    notification.textContent = message;

    document.body.appendChild(notification);

    // Auto remove after 3 seconds
    setTimeout(() => {
        notification.remove();
    }, 3000);
}

// API call helper with error handling
async function apiCall(endpoint, method = 'GET', data = null) {
    const options = {
        method: method,
        headers: {
            'Content-Type': 'application/json'
        },
        credentials: 'include'
    };

    if (data) {
        options.body = JSON.stringify(data);
    }

    try {
        const response = await fetch(`http://localhost:5000${endpoint}`, options);
        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || 'API call failed');
        }

        return { success: true, data: result, status: response.status };
    } catch (error) {
        return { success: false, error: error.message };
    }
}
