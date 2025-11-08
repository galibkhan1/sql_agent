// Chat application JavaScript
const API_BASE = '';

// DOM Elements
const chatMessages = document.getElementById('chat-messages');
const queryInput = document.getElementById('query-input');
const sendBtn = document.getElementById('send-btn');
const clearHistoryBtn = document.getElementById('clear-history-btn');
const topQuestionsDiv = document.getElementById('top-questions');
const historyListDiv = document.getElementById('history-list');
const quickQuestionsDiv = document.getElementById('quick-questions');

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    loadTopQuestions();
    loadFrequentQuestions();
    loadHistory();
    
    // Event listeners
    sendBtn.addEventListener('click', sendQuery);
    queryInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendQuery();
        }
    });
    
    clearHistoryBtn.addEventListener('click', clearHistory);
});

// Send query
async function sendQuery() {
    const query = queryInput.value.trim();
    if (!query) return;
    
    // Disable input
    queryInput.disabled = true;
    sendBtn.disabled = true;
    
    // Add user message
    addMessage('user', query);
    queryInput.value = '';
    
    // Show loading
    const loadingId = addMessage('assistant', 'Processing your query...', true);
    
    try {
        const response = await fetch(`${API_BASE}/api/query`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ query }),
        });
        
        const result = await response.json();
        
        // Remove loading message
        removeMessage(loadingId);
        
        // Add response
        if (result.success) {
            displayQueryResult(result);
        } else {
            addMessage('assistant', `Error: ${result.error}`, false, true);
        }
        
        // Reload top questions and history
        loadTopQuestions();
        loadFrequentQuestions();
        loadHistory();
        
    } catch (error) {
        removeMessage(loadingId);
        addMessage('assistant', `Error: ${error.message}`, false, true);
    } finally {
        queryInput.disabled = false;
        sendBtn.disabled = false;
        queryInput.focus();
    }
}

// Add message to chat
function addMessage(type, content, isLoading = false, isError = false) {
    const messageId = 'msg-' + Date.now();
    const messageDiv = document.createElement('div');
    messageDiv.id = messageId;
    messageDiv.className = `message message-${type}`;
    
    const bubble = document.createElement('div');
    bubble.className = 'message-bubble';
    
    if (isLoading) {
        bubble.innerHTML = '<em>' + content + '</em>';
    } else if (isError) {
        bubble.className += ' error-message';
        bubble.textContent = content;
    } else {
        bubble.textContent = content;
    }
    
    const time = document.createElement('div');
    time.className = 'message-time';
    time.textContent = new Date().toLocaleTimeString();
    
    messageDiv.appendChild(bubble);
    messageDiv.appendChild(time);
    chatMessages.appendChild(messageDiv);
    
    // Remove welcome message if exists
    const welcomeMsg = chatMessages.querySelector('.welcome-message');
    if (welcomeMsg) {
        welcomeMsg.remove();
    }
    
    // Scroll to bottom
    chatMessages.scrollTop = chatMessages.scrollHeight;
    
    return messageId;
}

// Remove message
function removeMessage(messageId) {
    const message = document.getElementById(messageId);
    if (message) {
        message.remove();
    }
}

// Display query result
function displayQueryResult(result) {
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message message-assistant';
    
    const bubble = document.createElement('div');
    bubble.className = 'message-bubble';
    
    // SQL Query
    const sqlDiv = document.createElement('div');
    sqlDiv.className = 'sql-query';
    sqlDiv.textContent = result.sql_query;
    bubble.appendChild(sqlDiv);
    
    // Results
    if (result.results && result.results.length > 0) {
        const table = createResultsTable(result.results);
        bubble.appendChild(table);
        
        const badge = document.createElement('span');
        badge.className = 'success-badge';
        badge.textContent = `Found ${result.row_count} row(s)`;
        bubble.appendChild(badge);
    } else {
        const noResults = document.createElement('div');
        noResults.textContent = 'No results found.';
        noResults.style.padding = '12px';
        noResults.style.color = 'var(--text-secondary)';
        bubble.appendChild(noResults);
    }
    
    const time = document.createElement('div');
    time.className = 'message-time';
    time.textContent = new Date().toLocaleTimeString();
    
    messageDiv.appendChild(bubble);
    messageDiv.appendChild(time);
    chatMessages.appendChild(messageDiv);
    
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Create results table
function createResultsTable(results) {
    const table = document.createElement('table');
    table.className = 'result-table';
    
    // Header
    const thead = document.createElement('thead');
    const headerRow = document.createElement('tr');
    const headers = Object.keys(results[0]);
    
    headers.forEach(header => {
        const th = document.createElement('th');
        th.textContent = header;
        headerRow.appendChild(th);
    });
    
    thead.appendChild(headerRow);
    table.appendChild(thead);
    
    // Body
    const tbody = document.createElement('tbody');
    results.forEach(row => {
        const tr = document.createElement('tr');
        headers.forEach(header => {
            const td = document.createElement('td');
            td.textContent = row[header] !== null ? row[header] : 'NULL';
            tr.appendChild(td);
        });
        tbody.appendChild(tr);
    });
    
    table.appendChild(tbody);
    return table;
}

// Load top questions
async function loadTopQuestions() {
    try {
        const response = await fetch(`${API_BASE}/api/top-questions?limit=10`);
        const result = await response.json();
        
        if (result.success && result.questions.length > 0) {
            topQuestionsDiv.innerHTML = '';
            result.questions.forEach((item, index) => {
                const questionDiv = document.createElement('div');
                questionDiv.className = 'question-item';
                questionDiv.innerHTML = `
                    <div class="question-text">${escapeHtml(item.question)}</div>
                    <div class="question-count">Asked ${item.count} time(s)</div>
                `;
                questionDiv.addEventListener('click', () => {
                    queryInput.value = item.question;
                    queryInput.focus();
                });
                topQuestionsDiv.appendChild(questionDiv);
            });
        } else {
            topQuestionsDiv.innerHTML = '<div class="empty-state">No questions yet</div>';
        }
    } catch (error) {
        topQuestionsDiv.innerHTML = '<div class="empty-state">Error loading questions</div>';
    }
}

// Load frequent questions for quick selection
async function loadFrequentQuestions() {
    try {
        const response = await fetch(`${API_BASE}/api/frequent-questions?limit=5`);
        const result = await response.json();
        
        if (result.success && result.questions.length > 0) {
            quickQuestionsDiv.innerHTML = '';
            result.questions.forEach(question => {
                const tag = document.createElement('span');
                tag.className = 'quick-question-tag';
                tag.textContent = question;
                tag.addEventListener('click', () => {
                    queryInput.value = question;
                    queryInput.focus();
                });
                quickQuestionsDiv.appendChild(tag);
            });
        }
    } catch (error) {
        console.error('Error loading frequent questions:', error);
    }
}

// Load history
async function loadHistory() {
    try {
        const response = await fetch(`${API_BASE}/api/history`);
        const result = await response.json();
        
        if (result.success && result.history.length > 0) {
            historyListDiv.innerHTML = '';
            result.history.slice().reverse().forEach(item => {
                const historyDiv = document.createElement('div');
                historyDiv.className = 'history-item';
                historyDiv.innerHTML = `
                    <div class="history-query">${escapeHtml(item.query)}</div>
                    <div class="history-time">${formatTime(item.timestamp)}</div>
                `;
                historyDiv.addEventListener('click', () => {
                    queryInput.value = item.query;
                    queryInput.focus();
                });
                historyListDiv.appendChild(historyDiv);
            });
        } else {
            historyListDiv.innerHTML = '<div class="empty-state">No queries yet</div>';
        }
    } catch (error) {
        historyListDiv.innerHTML = '<div class="empty-state">Error loading history</div>';
    }
}

// Clear history
async function clearHistory() {
    if (!confirm('Are you sure you want to clear the session history?')) {
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE}/api/history/clear`, {
            method: 'POST',
        });
        
        const result = await response.json();
        
        if (result.success) {
            historyListDiv.innerHTML = '<div class="empty-state">No queries yet</div>';
            chatMessages.innerHTML = `
                <div class="welcome-message">
                    <h2>👋 Welcome!</h2>
                    <p>Ask questions about your database in natural language.</p>
                    <div class="read-only-badge">🔒 Read-Only Mode: Only data retrieval queries are allowed</div>
                    <p><strong>Example queries:</strong></p>
                    <ul>
                        <li>"Show me all users"</li>
                        <li>"How many products are there?"</li>
                        <li>"What are the names of products with price greater than 100?"</li>
                    </ul>
                    <p class="security-note">⚠️ This system performs read-only operations. Data modification (INSERT, UPDATE, DELETE) is not supported.</p>
                </div>
            `;
        }
    } catch (error) {
        alert('Error clearing history: ' + error.message);
    }
}

// Utility functions
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

function formatTime(timestamp) {
    const date = new Date(timestamp);
    return date.toLocaleString();
}

