/**
 * Chat UI - Rendering & Events (without audio)
 */

class ChatUI {
    constructor(backend, audioManager) {
        this.backend = backend;
        this.audioManager = audioManager;
        
        // DOM elements
        this.sidebar = document.querySelector('.ai-sidebar');
        this.centerContent = document.querySelector('.ai-center-content');
        this.chatMessages = document.querySelector('.chat-messages');
        this.chatInput = document.querySelector('.chat-input-field');
        this.sendBtn = document.querySelector('.send-btn');
        this.newChatBtn = document.querySelector('.new-chat-btn');
        
        this.init();
    }

    init() {
        // Setup sidebar
        this.renderSidebar();
        
        // Setup event listeners
        this.sendBtn.addEventListener('click', () => this.handleSend());
        this.chatInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.handleSend();
        });
        this.newChatBtn.addEventListener('click', () => this.handleNewChat());

        // Lock body scroll when popup is active
        const aiPopup = document.getElementById('ai-popup');
        const observer = new MutationObserver(() => {
            if (aiPopup.classList.contains('active')) {
                document.body.style.overflow = 'hidden';
            } else {
                document.body.style.overflow = '';
            }
        });
        observer.observe(aiPopup, { attributes: true, attributeFilter: ['class'] });

        // Prevent scroll propagation from chat messages
        this.chatMessages.addEventListener('wheel', (e) => {
            const isScrollable = this.chatMessages.scrollHeight > this.chatMessages.clientHeight;
            if (isScrollable) {
                e.stopPropagation();
            }
        }, { passive: true });
        
        // Load existing state
        if (this.backend.messages.length > 0) {
            this.showChatView();
            this.renderMessages();
        } else if (this.backend.persona) {
            this.showChatView();
        } else {
            this.showWelcome();
        }
    }

    // Render sidebar with company branding and chat history
    renderSidebar() {
        const sidebarHeader = this.sidebar.querySelector('.ai-sidebar-header');
        sidebarHeader.innerHTML = `
            <div style="text-align: center; padding: 1rem 0; border-bottom: 1px solid #e2e8f0; margin-bottom: 1rem;">
                <h2 style="color: #1e293b; margin: 0; font-size: 1.2rem; font-weight: 600;">Ultimate Solutions</h2>
                <p style="color: #64748b; margin: 0.25rem 0 0 0; font-size: 0.75rem;">Est. 2007 | Jeddah, KSA</p>
            </div>
            <h3 style="color: #1e293b; font-size: 0.9rem; margin-bottom: 0.5rem;">Chat History</h3>
        `;
        
        // Render chat history
        this.renderChatHistory();
    }

    // Render chat history list
    renderChatHistory() {
        const historyList = this.sidebar.querySelector('.ai-history-list');
        historyList.innerHTML = '';
        
        if (this.backend.messages.length === 0) {
            historyList.innerHTML = '<div style="color: #94a3b8; font-size: 0.85rem; padding: 1rem; text-align: center;">No conversations yet</div>';
            return;
        }
        
        // Get unique conversation snippets (first user message of each session)
        const conversations = this.backend.messages
            .filter(m => m.role === 'user')
            .slice(-10)
            .reverse();
        
        conversations.forEach(msg => {
            const item = document.createElement('div');
            item.className = 'history-item';
            item.textContent = msg.content.substring(0, 40) + (msg.content.length > 40 ? '...' : '');
            historyList.appendChild(item);
        });
    }

    // Show welcome screen with header and persona selection
    showWelcome() {
        this.centerContent.style.display = 'flex';
        this.chatMessages.style.display = 'none';
        
        this.centerContent.innerHTML = `
            <div style="text-align: center; max-width: 700px; width: 100%;">
                <div class="app-header" style="margin-bottom: 3rem;">
                    <h1 style="color: #1E3A8A; font-size: 2rem; margin-bottom: 0.5rem; font-weight: 700;">
                        Nora - ERP Solutions Consultant
                    </h1>
                    <p style="color: #6B7280; font-size: 1rem;">
                        Ultimate Solutions | Serving businesses across the GCC since 2007
                    </p>
                </div>
                
                <h2 style="color: #1E3A8A; margin-bottom: 0.75rem; font-size: 1.5rem; font-weight: 600;">How can I help you today?</h2>
                <p style="color: #6B7280; margin-bottom: 2.5rem; font-size: 0.95rem;">Choose one to get started</p>
                
                <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 2rem; width: 100%;">
                    <button class="persona-card" data-persona="nora" style="
                        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                        border: none;
                        border-radius: 16px;
                        padding: 2.5rem 2rem;
                        color: white;
                        cursor: pointer;
                        transition: all 0.3s ease;
                        text-align: center;
                        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
                        position: relative;
                        overflow: hidden;
                    ">
                        <div style="font-size: 3rem; margin-bottom: 1rem;">💼</div>
                        <h3 style="margin-bottom: 0.75rem; font-size: 1.25rem; font-weight: 600; color: white;">I'm New Here</h3>
                        <p style="font-size: 0.95rem; line-height: 1.5; color: rgba(255, 255, 255, 0.9); margin: 0;">Explore ERP solutions for my business</p>
                    </button>
                    
                    <button class="persona-card" data-persona="layla" style="
                        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
                        border: none;
                        border-radius: 16px;
                        padding: 2.5rem 2rem;
                        color: white;
                        cursor: pointer;
                        transition: all 0.3s ease;
                        text-align: center;
                        box-shadow: 0 4px 15px rgba(240, 147, 251, 0.3);
                        position: relative;
                        overflow: hidden;
                    ">
                        <div style="font-size: 3rem; margin-bottom: 1rem;">🎯</div>
                        <h3 style="margin-bottom: 0.75rem; font-size: 1.25rem; font-weight: 600; color: white;">Existing Customer</h3>
                        <p style="font-size: 0.95rem; line-height: 1.5; color: rgba(255, 255, 255, 0.9); margin: 0;">Get help with my current system</p>
                    </button>
                </div>
            </div>
        `;
        
        // Add hover effects
        document.querySelectorAll('.persona-card').forEach(card => {
            card.addEventListener('mouseenter', (e) => {
                e.currentTarget.style.transform = 'translateY(-8px)';
                e.currentTarget.style.boxShadow = '0 12px 30px rgba(102, 126, 234, 0.4)';
            });
            card.addEventListener('mouseleave', (e) => {
                e.currentTarget.style.transform = 'translateY(0)';
                e.currentTarget.style.boxShadow = '0 4px 15px rgba(102, 126, 234, 0.3)';
            });
            card.addEventListener('click', (e) => {
                const persona = e.currentTarget.dataset.persona;
                this.selectPersona(persona);
            });
        });
    }

    // Handle persona selection
    async selectPersona(personaId) {
        this.backend.setPersona(personaId);
        
        // Initialize backend if needed
        if (!this.backend.sessionId) {
            try {
                await this.backend.initialize();
            } catch (error) {
                alert('Failed to initialize chat. Please try again.');
                return;
            }
        }
        
        this.showChatView();
    }

    // Show chat view
    showChatView() {
        this.centerContent.style.display = 'none';
        this.chatMessages.style.display = 'block';
        
        // Clear and show initial state if no messages
        if (this.backend.messages.length === 0) {
            this.chatMessages.innerHTML = `
                <div style="text-align: center; padding: 2rem; color: #6B7280;">
                    <div style="font-size: 3rem; margin-bottom: 1rem;">👋</div>
                    <p>Hello! I'm ${this.backend.persona === 'layla' ? 'Layla' : 'Nora'}. How can I assist you today?</p>
                </div>
            `;
        }
    }

    // Render all messages
    renderMessages() {
        this.chatMessages.innerHTML = '';
        this.backend.messages.forEach(msg => {
            this.appendMessage(msg.role, msg.content, msg.audioFile, false);
        });
        this.scrollToBottom();
    }

    // Append single message
    appendMessage(role, content, audioFile = null, animate = true) {
        const wrapper = document.createElement('div');
        wrapper.className = `message-wrapper ${role === 'user' ? 'me' : 'ai'}`;
        
        if (animate) {
            wrapper.style.opacity = '0';
            wrapper.style.transform = 'translateY(10px)';
        }
        
        wrapper.innerHTML = `
            <div class="message-label">${role === 'user' ? 'ME' : 'OUR AI'}</div>
            <div class="message-bubble">
                ${this.formatMessage(content)}
            </div>
        `;
        
        this.chatMessages.appendChild(wrapper);
        
        // Add audio player if audio file exists
        if (audioFile && role === 'assistant') {
            const audioDom = this.audioManager.createAudioPlayer(audioFile);
            const bubble = wrapper.querySelector('.message-bubble');
            bubble.appendChild(audioDom);
        }
        
        // Force immediate scroll before animation
        this.scrollToBottom();
        
        if (animate) {
            requestAnimationFrame(() => {
                wrapper.style.transition = 'all 0.3s ease';
                wrapper.style.opacity = '1';
                wrapper.style.transform = 'translateY(0)';
                // Scroll again after animation
                setTimeout(() => this.scrollToBottom(), 350);
            });
        }
    }

    // Format message content (preserve line breaks, etc.)
    formatMessage(content) {
        return content
            .replace(/\n/g, '<br>')
            .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
            .replace(/\*(.*?)\*/g, '<em>$1</em>');
    }

    // Show typing indicator
    showTyping() {
        const typing = document.createElement('div');
        typing.className = 'message-wrapper ai typing-indicator';
        typing.innerHTML = `
            <div class="message-label">OUR AI</div>
            <div class="message-bubble">
                <span></span><span></span><span></span>
            </div>
        `;
        this.chatMessages.appendChild(typing);
        this.scrollToBottom();
    }

    // Remove typing indicator
    removeTyping() {
        const typing = this.chatMessages.querySelector('.typing-indicator');
        if (typing) typing.remove();
    }

    // Handle send message
    async handleSend() {
        const message = this.chatInput.value.trim();
        if (!message) return;
        
        // Clear input
        this.chatInput.value = '';
        
        // Append user message
        this.appendMessage('user', message);
        
        // Show typing
        this.showTyping();
        
        try {
            const response = await this.backend.sendMessage(message);
            this.removeTyping();
            this.appendMessage('assistant', response.response, response.audio_file);
            this.renderChatHistory();
        } catch (error) {
            this.removeTyping();
            this.appendMessage('assistant', '❌ Sorry, something went wrong. Please try again.');
        }
    }

    // Handle new chat
    async handleNewChat() {
        if (confirm('Start a new conversation? Current chat will be saved in history.')) {
            this.backend.reset();
            this.showWelcome();
            this.renderChatHistory();
        }
    }

    // Scroll to bottom
    scrollToBottom() {
        requestAnimationFrame(() => {
            this.chatMessages.scrollTop = this.chatMessages.scrollHeight;
        });
}
}