/**
 * Chat Backend - API Communication & State Management
 */

const API_BASE = 'http://localhost:8000';

class ChatBackend {
    constructor() {
        this.sessionId = localStorage.getItem('chat_session_id');
        this.conversationId = localStorage.getItem('chat_conversation_id');
        this.persona = localStorage.getItem('chat_persona');
        this.messages = JSON.parse(localStorage.getItem('chat_messages') || '[]');
        this.voiceEnabled = localStorage.getItem('chat_voice_enabled') !== 'false';
    }

    // Save state to localStorage
    save() {
        localStorage.setItem('chat_session_id', this.sessionId || '');
        localStorage.setItem('chat_conversation_id', this.conversationId || '');
        localStorage.setItem('chat_persona', this.persona || '');
        localStorage.setItem('chat_messages', JSON.stringify(this.messages));
        localStorage.setItem('chat_voice_enabled', this.voiceEnabled);
    }

    // Initialize conversation
    async initialize() {
        try {
            const response = await fetch(`${API_BASE}/conversation/initialize`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ session_id: this.sessionId })
            });

            if (!response.ok) throw new Error('Failed to initialize');

            const data = await response.json();
            this.sessionId = data.session_id;
            this.conversationId = data.conversation_id;
            this.save();
            
            console.log('✅ Chat initialized:', data.conversation_id);
            return data;
        } catch (error) {
            console.error('❌ Initialize error:', error);
            throw error;
        }
    }

    // Send message and get response
    async sendMessage(message) {
        try {
            const response = await fetch(`${API_BASE}/conversation/message`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    session_id: this.sessionId,
                    message: message,
                    generate_voice: this.voiceEnabled,
                    voice_language: 'auto'
                })
            });

            // Handle expired session (backend restarted)
            if (response.status === 404) {
                console.log('⚠️ Session expired, reinitializing...');
                this.reset();
                await this.initialize();
                // Retry message
                return await this.sendMessage(message);
            }

            if (!response.ok) throw new Error('Failed to send message');

            const data = await response.json();
            
            // Add messages to history
            this.messages.push({
                role: 'user',
                content: message,
                timestamp: new Date().toISOString()
            });
            
            this.messages.push({
                role: 'assistant',
                content: data.response,
                audioFile: data.audio_file,
                timestamp: new Date().toISOString()
            });
            
            this.save();
            return data;
        } catch (error) {
            console.error('❌ Send message error:', error);
            throw error;
        }
    }

    // Get conversation summary
    async getSummary() {
        try {
            const response = await fetch(`${API_BASE}/conversation/summary`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ session_id: this.sessionId })
            });

            if (!response.ok) throw new Error('Failed to get summary');
            return await response.json();
        } catch (error) {
            console.error('❌ Summary error:', error);
            throw error;
        }
    }

    // Reset conversation
    reset() {
        this.sessionId = null;
        this.conversationId = null;
        this.persona = null;
        this.messages = [];
        this.save();
    }

    // Set persona
    setPersona(personaId) {
        this.persona = personaId;
        this.save();
    }

    // Get audio URL
    getAudioUrl(filename) {
        return `${API_BASE}/audio/${filename}`;
    }
}