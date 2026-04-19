document.addEventListener('DOMContentLoaded', () => {
    const chatForm = document.getElementById('chat-form');
    const chatInput = document.getElementById('chat-input');
    const chatHistory = document.getElementById('chat-history');
    const loadingState = document.getElementById('loading-state');
    const dashboardGrid = document.getElementById('dashboard-grid');

    // Handle form submission
    chatForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const query = chatInput.value.trim();
        if (!query) return;

        // Add user message
        addMessage(query, 'user');
        chatInput.value = '';

        // Show loading state
        loadingState.style.display = 'flex';
        chatHistory.scrollTop = chatHistory.scrollHeight;

        try {
            const response = await fetch('/api/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ query })
            });

            const data = await response.json();
            
            // Hide loading and add bot response
            loadingState.style.display = 'none';
            addMessage(data.answer, 'bot');
        } catch (error) {
            console.error('Error:', error);
            loadingState.style.display = 'none';
            addMessage('Sorry, I am having trouble connecting right now.', 'bot');
        }
    });

    // Helper to add a message to the UI
    function addMessage(text, sender) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${sender}-message`;
        
        const contentDiv = document.createElement('div');
        contentDiv.className = 'message-content';
        contentDiv.textContent = text;
        
        messageDiv.appendChild(contentDiv);
        chatHistory.appendChild(messageDiv);
        
        // Scroll to bottom
        chatHistory.scrollTop = chatHistory.scrollHeight;
    }

    // Expose sendQuickQuery to global scope for the inline onclick handlers
    window.sendQuickQuery = (query) => {
        chatInput.value = query;
        chatForm.dispatchEvent(new Event('submit', { cancelable: true }));
    };

    // Load Dashboard Data
    async function loadDashboardData() {
        try {
            const response = await fetch('/api/data');
            const data = await response.json();
            
            // Render Halls
            data.halls.forEach(hall => {
                const card = createCard(hall.name, hall.description, 'Hall');
                dashboardGrid.appendChild(card);
            });

            // Render a couple of featured sessions
            data.sessions.slice(0, 2).forEach(session => {
                const card = createSessionCard(session);
                dashboardGrid.appendChild(card);
            });

            // Render Help Desk
            const helpCard = createCard('Help Desk', data.help_desk.description, data.help_desk.location);
            dashboardGrid.appendChild(helpCard);

        } catch (error) {
            console.error('Failed to load dashboard data:', error);
            dashboardGrid.innerHTML = '<p style="color: var(--text-secondary)">Could not load event data.</p>';
        }
    }

    function createCard(title, desc, meta) {
        const card = document.createElement('div');
        card.className = 'info-card';
        card.innerHTML = `
            <div class="card-title">${title}</div>
            <div class="card-desc">${desc}</div>
            <div class="card-meta">${meta}</div>
        `;
        return card;
    }

    function createSessionCard(session) {
        const card = document.createElement('div');
        card.className = 'info-card';
        card.innerHTML = `
            <div class="card-title">${session.title}</div>
            <div class="card-desc">Location: ${session.hall}</div>
            <div class="card-meta">
                <span>${session.time}</span>
                <span class="tag">${session.tag}</span>
            </div>
        `;
        return card;
    }

    // Initialize Dashboard
    loadDashboardData();
});
