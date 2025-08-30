document.addEventListener('DOMContentLoaded', () => {
    const chatMessages = document.getElementById('chatMessages');
    const chatInput = document.getElementById('chatInput');
    const chatForm = document.getElementById('chatForm');

    // Function to scroll to the bottom of the chat
    function scrollToBottom() {
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    // Handle form submission
    chatForm.addEventListener('submit', (e) => {
        e.preventDefault(); // prevent page reload

        const messageText = chatInput.value.trim();
        if (!messageText) return;

        // Append user message
        const userMessageDiv = document.createElement('div');
        userMessageDiv.className = 'message user-message fade-in';
        userMessageDiv.innerHTML = `<div class="message-bubble user-bubble"><p>${messageText}</p></div>`;
        chatMessages.appendChild(userMessageDiv);
        scrollToBottom();

        // Send to Flask backend
        const formData = new FormData(chatForm);
        fetch("/get-recommendations", {
            method: "POST",
            body: formData
        })
        .then(res => res.json())
        .then(data => {
            if (data.ai) {
                const aiResponseDiv = document.createElement('div');
                aiResponseDiv.className = 'message ai-message fade-in';
                aiResponseDiv.innerHTML = `
                    <div class="message-bubble ai-bubble">
                        <p class="sender-name">Tailsphere</p>
                        <p>${data.ai}</p>
                    </div>
                `;
                chatMessages.appendChild(aiResponseDiv);
                scrollToBottom();
            }
        })
        .catch(err => console.error("Error:", err));

        chatInput.value = ''; // clear input
    });

    // Highlight sidebar items on click
    document.querySelectorAll('.action-item').forEach(item => {
        item.addEventListener('click', function() {
            document.querySelectorAll('.action-item').forEach(el => el.classList.remove('active'));
            this.classList.add('active');
            console.log(`${this.querySelector('span').textContent} clicked!`);
        });
    });

    // Scroll initially
    scrollToBottom();
});
