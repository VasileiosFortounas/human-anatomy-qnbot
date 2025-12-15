// frontend/static/js/chat.js
const API_URL = 'http://127.0.0.1:8000/v1/ask_bones'; // <-- CRITICAL: Points to the FastAPI endpoint

// Function executed when the user clicks 'Send'
async function sendMessage() {
    const inputElement = document.getElementById('user-input');
    const chatWindow = document.getElementById('chat-window');
    const question = inputElement.value;
    
    if (!question.trim()) return;

    // 1. Display user message
    chatWindow.innerHTML += `<p class="user-message">You: ${question}</p>`;
    inputElement.value = '';
    
    // Auto-scroll to the bottom of the chat
    chatWindow.scrollTop = chatWindow.scrollHeight;

    // 2. Make the API call to the FastAPI Backend
    try {
        const response = await fetch(API_URL, {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            // The JSON structure MUST match the Pydantic 'Question' model in FastAPI
            body: JSON.stringify({ user_input: question })
        });

        if (!response.ok) {
            throw new Error(`HTTP error! Status: ${response.status}`);
        }

        const data = await response.json();
        const botResponse = data.response_text;

        // 3. Display the bot's answer
        chatWindow.innerHTML += `<p class="bot-message">Bot: ${botResponse}</p>`;
        
    } catch (error) {
        console.error('API Communication Error:', error);
        chatWindow.innerHTML += `<p class="error-message">Error: Could not connect to the QNBOT API on port 8000.</p>`;
    }
    
    chatWindow.scrollTop = chatWindow.scrollHeight;
}