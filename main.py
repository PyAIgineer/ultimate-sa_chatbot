"""
Main Orchestrator - Financial Consultant Chatbot
Karim Al-Hassan - Senior Financial Solutions Consultant

Usage:
    python main.py
"""
import asyncio
import logging
import sys
import uuid
from datetime import datetime
from pathlib import Path

# Import custom modules
from llm_interface import financial_consultant
from voice_manager import voice_manager

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class FinancialConsultantChatbot:
    """
    Main orchestrator for Karim Al-Hassan Financial Consultant chatbot
    Handles initialization, conversation flow, and voice generation
    """
    
    def __init__(self):
        """Initialize the chatbot system"""
        self.session_id = str(uuid.uuid4())
        self.conversation_id = f"conv_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        self.is_initialized = False
        
        logger.info("=" * 60)
        logger.info("Financial Consultant Chatbot - Karim Al-Hassan")
        logger.info("=" * 60)
    
    async def initialize(self) -> bool:
        """Initialize all components"""
        try:
            logger.info("\n🔧 Initializing chatbot components...")
            
            # 1. Initialize conversation LLM (GPT-3.5-turbo)
            logger.info("📡 Initializing GPT-3.5-turbo for conversation...")
            if not financial_consultant.initialize_llm():
                logger.error("❌ Failed to initialize conversation LLM")
                return False
            logger.info("✅ Conversation LLM initialized")
            
            # 2. Initialize summarizer (Groq)
            logger.info("📡 Initializing Groq for summaries...")
            if financial_consultant.initialize_summarizer():
                logger.info("✅ Groq summarizer initialized")
            else:
                logger.warning("⚠️  Groq summarizer not available (optional)")
            
            # 3. Start conversation with memory
            logger.info(f"💾 Starting conversation: {self.conversation_id}")
            if not financial_consultant.start_conversation(
                conversation_id=self.conversation_id
            ):
                logger.error("❌ Failed to start conversation")
                return False
            logger.info("✅ Conversation memory initialized (5 exchanges)")
            
            # 4. Check voice manager (gtts)
            logger.info("🔊 Checking voice manager (Google TTS)...")
            voice_info = voice_manager.get_info()
            logger.info(f"✅ Voice manager ready - Audio files: {voice_info['audio_files_count']}")
            
            self.is_initialized = True
            logger.info("\n✅ All components initialized successfully!\n")
            return True
            
        except Exception as e:
            logger.error(f"❌ Initialization failed: {e}")
            return False
    
    async def generate_voice_response(self, text: str, language: str = 'auto') -> dict:
        """
        Generate voice response using Google TTS (gtts)
        
        Args:
            text: Text to convert to speech
            language: Language code ('en', 'ar', 'hi', or 'auto' for detection)
            
        Returns:
            Dict with audio file path and success status
        """
        try:
            logger.info(f"🔊 Generating voice response (language: {language})...")
            
            # Use simplified voice manager
            audio_file = await voice_manager.text_to_speech(
                text=text,
                language=language
            )
            
            if audio_file:
                logger.info(f"✅ Voice generated: {audio_file}")
                return {
                    "success": True,
                    "audio_file": audio_file
                }
            else:
                logger.warning("⚠️  Voice generation failed")
                return {
                    "success": False,
                    "audio_file": None
                }
                
        except Exception as e:
            logger.error(f"❌ Voice generation error: {e}")
            return {
                "success": False,
                "audio_file": None,
                "error": str(e)
            }
    
    async def process_message(self, user_input: str, generate_voice: bool = True) -> dict:
        """
        Process user message and generate response
        
        Args:
            user_input: User's message
            generate_voice: Whether to generate voice response
            
        Returns:
            Dict with response, voice file, and metadata
        """
        try:
            if not self.is_initialized:
                logger.error("❌ Chatbot not initialized")
                return {
                    "success": False,
                    "error": "Chatbot not initialized"
                }
            
            # Generate text response
            logger.info(f"\n👤 User: {user_input}")
            response_data = await financial_consultant.generate_response(user_input)
            
            if not response_data['success']:
                return response_data
            
            ai_response = response_data['response']
            logger.info(f"🤖 Karim: {ai_response[:100]}...")
            
            # Generate voice if requested
            voice_data = None
            if generate_voice:
                # Use auto language detection in voice_manager
                voice_data = await self.generate_voice_response(ai_response, language='auto')
            
            return {
                "success": True,
                "response": ai_response,
                "voice": voice_data,
                "conversation_id": self.conversation_id,
                "exchange_count": response_data.get('exchange_count', 0)
            }
            
        except Exception as e:
            logger.error(f"❌ Message processing error: {e}")
            return {
                "success": False,
                "error": str(e)
            }
    
    async def get_conversation_summary(self) -> str:
        """Get conversation summary"""
        try:
            summary = await financial_consultant.summarize_conversation()
            return summary if summary else "No summary available yet"
        except Exception as e:
            logger.error(f"❌ Summary generation error: {e}")
            return f"Error generating summary: {e}"
    
    def get_status(self) -> dict:
        """Get chatbot status"""
        status = financial_consultant.get_status()
        status['session_id'] = self.session_id
        status['conversation_id'] = self.conversation_id
        return status
    
    async def run_interactive_mode(self):
        """Run chatbot in interactive CLI mode"""
        print("\n" + "=" * 60)
        print("🤝 Karim Al-Hassan - Financial Solutions Consultant")
        print("   Ultimate Solutions | 15 Years of ERP Excellence")
        print("=" * 60)
        print("\nCommands:")
        print("  - Type your message to chat")
        print("  - 'summary' - Get conversation summary")
        print("  - 'status' - Show conversation status")
        print("  - 'voice off' - Disable voice responses")
        print("  - 'voice on' - Enable voice responses")
        print("  - 'quit' or 'exit' - End conversation")
        print("\n" + "-" * 60 + "\n")
        
        voice_enabled = True
        
        while True:
            try:
                # Get user input
                user_input = input("You: ").strip()
                
                if not user_input:
                    continue
                
                # Handle commands
                if user_input.lower() in ['quit', 'exit', 'bye']:
                    print("\n👋 Karim: Thank you for your time! Feel free to reach out")
                    print("         anytime for your ERP needs. Insha'Allah, we'll talk soon!")
                    break
                
                elif user_input.lower() == 'summary':
                    print("\n📊 Generating conversation summary...")
                    summary = await self.get_conversation_summary()
                    print(f"\nSummary: {summary}\n")
                    continue
                
                elif user_input.lower() == 'status':
                    status = self.get_status()
                    print(f"\n📈 Status:")
                    print(f"   Conversation ID: {status['conversation_id']}")
                    print(f"   Exchanges: {status['current_exchanges']}")
                    print(f"   Messages: {status['current_messages']}")
                    print(f"   LLM Ready: {status['llm_ready']}")
                    print(f"   Voice: {'Enabled' if voice_enabled else 'Disabled'}\n")
                    continue
                
                elif user_input.lower() == 'voice off':
                    voice_enabled = False
                    print("🔇 Voice responses disabled\n")
                    continue
                
                elif user_input.lower() == 'voice on':
                    voice_enabled = True
                    print("🔊 Voice responses enabled\n")
                    continue
                
                # Process message
                result = await self.process_message(user_input, generate_voice=voice_enabled)
                
                if result['success']:
                    print(f"\nKarim: {result['response']}\n")
                    
                    # Show voice status
                    if voice_enabled and result.get('voice'):
                        voice = result['voice']
                        if voice.get('audio_file'):
                            print(f"🔊 Voice saved: {voice['audio_file']}")
                        elif voice.get('use_browser_fallback'):
                            print("🔊 Voice: Use browser TTS for playback")
                    
                    print(f"💬 Exchange {result['exchange_count']}/5\n")
                else:
                    print(f"\n❌ Error: {result.get('error', 'Unknown error')}\n")
                
            except KeyboardInterrupt:
                print("\n\n👋 Conversation interrupted. Goodbye!")
                break
            except Exception as e:
                logger.error(f"Error in interactive mode: {e}")
                print(f"\n❌ Error: {e}\n")


async def main():
    """Main entry point"""
    try:
        # Create chatbot instance
        chatbot = FinancialConsultantChatbot()
        
        # Initialize
        if not await chatbot.initialize():
            logger.error("Failed to initialize chatbot")
            sys.exit(1)
        
        # Run interactive mode
        await chatbot.run_interactive_mode()
        
        # Show final summary
        print("\n📊 Final conversation summary:")
        summary = await chatbot.get_conversation_summary()
        print(f"   {summary}\n")
        
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    # Run the chatbot
    asyncio.run(main())