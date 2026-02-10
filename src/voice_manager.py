"""
Voice Manager - Simplified Google Text-to-Speech
Simple voice generation using gtts (Google Text-to-Speech)
"""
import os
import logging
from typing import Optional
from gtts import gTTS
from langdetect import detect

logger = logging.getLogger(__name__)


class VoiceManager:
    """
    Simple voice manager using Google Text-to-Speech (gtts)
    Converts text responses to speech audio files
    """
    
    def __init__(self):
        """Initialize voice manager with gtts"""
        # Create audio output directory
        current_dir = os.path.dirname(os.path.abspath(__file__))
        root_dir = os.path.dirname(current_dir)  # Go one level up to root
        self.audio_dir = os.path.join(root_dir, "audio_output")
        os.makedirs(self.audio_dir, exist_ok=True)
        
        logger.info("VoiceManager initialized with Google TTS")
        logger.info(f"Audio output directory: {self.audio_dir}")
    
    def _detect_language(self, text: str) -> str:
        """
        Auto-detect language from text
        
        Args:
            text: Text to analyze
            
        Returns:
            Language code (e.g., 'en', 'ar', 'hi')
        """
        try:
            detected_lang = detect(text)
            logger.debug(f"Detected language: {detected_lang}")
            return detected_lang
        except Exception as e:
            logger.warning(f"Language detection failed: {e}, defaulting to English")
            return 'en'
    
    def _truncate_text(self, text: str, max_chars: int = 5000) -> str:
        """
        Truncate text to fit within character limit
        
        Args:
            text: Text to truncate
            max_chars: Maximum characters allowed
            
        Returns:
            Truncated text
        """
        if len(text) <= max_chars:
            return text
        
        # Try to truncate at sentence boundaries
        sentences = text.split('. ')
        truncated = ""
        
        for sentence in sentences:
            if len(truncated + sentence + '. ') <= max_chars:
                truncated += sentence + '. '
            else:
                break
        
        # If no complete sentences fit, truncate at word boundaries
        if not truncated.strip():
            words = text.split()
            truncated = ""
            for word in words:
                if len(truncated + word + ' ') <= max_chars:
                    truncated += word + ' '
                else:
                    break
        
        # Final fallback - hard truncate
        if not truncated.strip():
            truncated = text[:max_chars]
        
        if len(truncated) < len(text):
            logger.info(f"Text truncated from {len(text)} to {len(truncated.strip())} characters")
        
        return truncated.strip()
    
    async def text_to_speech(
        self, 
        text: str, 
        language: str = 'auto',
        filename: Optional[str] = None
    ) -> Optional[str]:
        """
        Convert text to speech using Google TTS
        
        Args:
            text: Text to convert to speech
            language: Language code ('en', 'ar', 'hi', or 'auto' for detection)
            filename: Optional custom filename (without extension)
            
        Returns:
            Path to generated audio file, or None if failed
        """
        try:
            # Auto-detect language if needed
            if language == 'auto':
                language = self._detect_language(text)
            
            # Truncate text if needed
            truncated_text = self._truncate_text(text, max_chars=5000)
            
            # Generate filename
            if filename is None:
                import time
                filename = f"response_{int(time.time())}"
            
            audio_file = os.path.join(self.audio_dir, f"{filename}.mp3")
            
            # Generate speech
            logger.info(f"Generating speech (language: {language}, length: {len(truncated_text)} chars)")
            tts = gTTS(text=truncated_text, lang=language, slow=False)
            tts.save(audio_file)
            
            logger.info(f"✅ Voice generated: {audio_file}")
            return audio_file
            
        except Exception as e:
            logger.error(f"❌ Failed to generate speech: {e}")
            return None
    
    def get_supported_languages(self) -> dict:
        """
        Get common supported languages for gtts
        
        Returns:
            Dictionary of language codes and names
        """
        return {
            'en': 'English',
            'ar': 'Arabic',
            'hi': 'Hindi',
            'ur': 'Urdu',
            'es': 'Spanish',
            'fr': 'French',
            'de': 'German',
            'it': 'Italian',
            'pt': 'Portuguese',
            'ru': 'Russian',
            'ja': 'Japanese',
            'ko': 'Korean',
            'zh-CN': 'Chinese (Simplified)'
        }
    
    def get_info(self) -> dict:
        """Get voice manager information"""
        audio_files = [f for f in os.listdir(self.audio_dir) if f.endswith('.mp3')] if os.path.exists(self.audio_dir) else []
        
        return {
            "engine": "Google Text-to-Speech (gtts)",
            "audio_directory": self.audio_dir,
            "audio_files_count": len(audio_files),
            "max_characters": 5000,
            "supports_auto_detection": True,
            "supported_languages": list(self.get_supported_languages().keys())
        }
    
    def clear_audio_files(self) -> int:
        """
        Clear all generated audio files
        
        Returns:
            Number of files removed
        """
        if not os.path.exists(self.audio_dir):
            return 0
        
        files_removed = 0
        for filename in os.listdir(self.audio_dir):
            if filename.endswith('.mp3'):
                try:
                    os.remove(os.path.join(self.audio_dir, filename))
                    files_removed += 1
                except Exception as e:
                    logger.warning(f"Failed to remove {filename}: {e}")
        
        logger.info(f"Cleared {files_removed} audio files")
        return files_removed


# Global voice manager instance
voice_manager = VoiceManager()