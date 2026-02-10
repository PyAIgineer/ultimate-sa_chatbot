/**
 * Audio Manager - Handle audio playback for chat responses
 */

class AudioManager {
    constructor(backend) {
        this.backend = backend;
        this.currentPlayer = null;
        this.autoPlay = false; // Set to true if you want auto-play
    }

    /**
     * Create audio player DOM element
     */
    createAudioPlayer(audioFile) {
        const wrapper = document.createElement('div');
        wrapper.className = 'audio-player-wrapper';
        wrapper.style.marginTop = '0.75rem';

        const audio = document.createElement('audio');
        audio.controls = true;
        audio.style.width = '100%';
        audio.style.height = '32px';
        audio.style.borderRadius = '20px';
        audio.style.outline = 'none';

        const source = document.createElement('source');
        source.src = this.backend.getAudioUrl(audioFile);
        source.type = 'audio/mpeg';

        audio.appendChild(source);
        wrapper.appendChild(audio);

        // Auto-play if enabled
        if (this.autoPlay) {
            this.playAudio(audio);
        }

        // Track current player
        audio.addEventListener('play', () => {
            // Pause previous player if exists
            if (this.currentPlayer && this.currentPlayer !== audio) {
                this.currentPlayer.pause();
            }
            this.currentPlayer = audio;
        });

        // Error handling
        audio.addEventListener('error', (e) => {
            console.error('❌ Audio playback error:', e);
            wrapper.innerHTML = '<span style="color: #ef4444; font-size: 12px;">⚠️ Audio playback failed</span>';
        });

        return wrapper;
    }

    /**
     * Play audio element
     */
    playAudio(audioElement) {
        audioElement.play().catch(err => {
            console.error('❌ Audio play error:', err);
        });
    }

    /**
     * Pause current audio
     */
    pauseCurrentAudio() {
        if (this.currentPlayer) {
            this.currentPlayer.pause();
        }
    }

    /**
     * Toggle auto-play
     */
    toggleAutoPlay() {
        this.autoPlay = !this.autoPlay;
        return this.autoPlay;
    }

    /**
     * Get auto-play status
     */
    isAutoPlayEnabled() {
        return this.autoPlay;
    }
}