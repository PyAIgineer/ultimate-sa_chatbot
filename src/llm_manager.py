""" LLM Manager - Handles API keys management and LLM initialization """
import os
import logging
from typing import Optional
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
# from langchain_community.callbacks.manager import get_openai_callback
from langchain_groq import ChatGroq
from contextlib import contextmanager

load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class LLMManager:
    """
    Manages LLM instance creation and API key handling  """
    def __init__(self):
        self.llm = None
        self.openai_api_key = None
        self.summarizer_llm = None
        self.groq_api_key = None
        self._load_environment()
        
    def _load_environment(self):
        """Load environment variables"""
        self.openai_api_key = os.getenv("OPENAI_API_KEY")
        if not self.openai_api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables")
        
        self.groq_api_key = os.getenv("GROQ_API_KEY")
        if not self.groq_api_key:
            logger.warning("GROQ_API_KEY not found - mid-term memory summarization will be disabled")
        
        logger.info("Environment variables loaded successfully")
    
    def initialize_llm(
        self, 
        model_name: str = "gpt-3.5-turbo",
        temperature: float = 0.7,                # Balanced wisdom and authenticity
        max_tokens: int = 700,                   # Prevents overwhelming responses (500-800 range)
        top_p: float = 0.9,                     # Maintains spiritual voice consistency
        frequency_penalty: float = 0.2,         # Reduces repetitive "dear seeker" patterns
        presence_penalty: float = 0.1
    ) -> ChatOpenAI:
        """
        Initialize and return LLM instance
        Args:
            model_name: Name of the model to use
            temperature: Temperature for response generation
            max_tokens: Maximum tokens in response            
        Returns:
            ChatOpenAI: Initialized LLM instance
        """
        try:
            self.llm = ChatOpenAI(
                api_key=self.openai_api_key,
                model_name=model_name,
                temperature=temperature,
                max_tokens=max_tokens,
                 model_kwargs={
                    "top_p": top_p,
                    "frequency_penalty": frequency_penalty,
                    "presence_penalty": presence_penalty
                }
            )
            logger.info(f"LLM initialized successfully with model: {model_name}")
            return self.llm
            
        except Exception as e:
            logger.error(f"Failed to initialize LLM: {str(e)}")
            raise
    
    def get_llm(self) -> Optional[ChatOpenAI]:
        """
        Get the current LLM instance
        Returns:
            ChatOpenAI: Current LLM instance or None if not initialized
        """
        if self.llm is None:
            logger.warning("LLM not initialized. Call initialize_llm() first.")
        return self.llm
    
    def initialize_summarizer_llm(self):
        """Initialize Groq for summarization"""
        try:
            self.summarizer_llm = ChatGroq(
                groq_api_key=os.getenv("GROQ_API_KEY"),
                model_name="llama-3.3-70b-versatile",
                temperature=0.1,
                max_tokens=500
            )
            logger.info("Groq summarizer initialized")
            return self.summarizer_llm
        except Exception as e:
            logger.error(f"Groq init failed: {e}")
            return None
    
    def get_summarizer_llm(self):
        return getattr(self, 'summarizer_llm', None)
    def is_summarizer_initialized(self):
        return getattr(self, 'summarizer_llm', None) is not None
    
    def is_initialized(self) -> bool:
        """
        Check if LLM is initialized
        Returns:
            bool: True if LLM is initialized, False otherwise
        """
        return self.llm is not None

# Global LLM manager instance
llm_manager = LLMManager()