"""
Short-Term Memory - Simplified Conversation History
Maintains contextual conversation history for chatbot
"""
import logging
from typing import List, Dict, Optional
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.messages import HumanMessage, AIMessage

logger = logging.getLogger(__name__)


class ShortTermMemory:
    """
    Simple conversation history manager
    Maintains a sliding window of recent exchanges for context
    """
    
    def __init__(self, conversation_id: str, window_size: int = 5):
        """
        Initialize short-term memory
        
        Args:
            conversation_id: Unique identifier for this conversation
            window_size: Number of exchanges (question-answer pairs) to remember
        """
        self.conversation_id = conversation_id
        self.window_size = window_size
        
        # LangChain's in-memory chat history
        self._chat_history = ChatMessageHistory()
        
        logger.info(f"ShortTermMemory initialized for conversation: {conversation_id} (window: {window_size})")
    
    def add_exchange(self, human_message: str, ai_message: str) -> bool:
        """
        Add a human-AI exchange to memory
        
        Args:
            human_message: User's message
            ai_message: AI's response
            
        Returns:
            bool: True if successful
        """
        try:
            # Add messages to history
            self._chat_history.add_user_message(human_message)
            self._chat_history.add_ai_message(ai_message)
            
            # Apply sliding window - keep only last N exchanges (2N messages)
            max_messages = self.window_size * 2
            if len(self._chat_history.messages) > max_messages:
                # Remove oldest messages to maintain window
                messages_to_remove = len(self._chat_history.messages) - max_messages
                self._chat_history.messages = self._chat_history.messages[messages_to_remove:]
            
            logger.debug(f"Exchange added. Total messages: {len(self._chat_history.messages)}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to add exchange: {e}")
            return False
    
    def get_history(self) -> List:
        """
        Get conversation history as LangChain messages
        
        Returns:
            List of HumanMessage and AIMessage objects
        """
        return self._chat_history.messages
    
    def get_formatted_history(self) -> List[Dict[str, str]]:
        """
        Get conversation history as formatted dictionaries
        
        Returns:
            List of dicts with 'role' and 'content' keys
        """
        formatted = []
        for msg in self._chat_history.messages:
            if isinstance(msg, HumanMessage):
                formatted.append({"role": "user", "content": msg.content})
            elif isinstance(msg, AIMessage):
                formatted.append({"role": "assistant", "content": msg.content})
        
        return formatted
    
    def get_exchange_count(self) -> int:
        """Get number of complete exchanges (question-answer pairs)"""
        return len(self._chat_history.messages) // 2
    
    def get_message_count(self) -> int:
        """Get total number of messages"""
        return len(self._chat_history.messages)
    
    def clear_history(self):
        """Clear all conversation history"""
        self._chat_history.clear()
        logger.info(f"Conversation history cleared for: {self.conversation_id}")
    
    def get_status(self) -> Dict[str, any]:
        """Get current memory status"""
        return {
            "conversation_id": self.conversation_id,
            "window_size": self.window_size,
            "current_exchanges": self.get_exchange_count(),
            "current_messages": self.get_message_count(),
            "max_messages": self.window_size * 2
        }


def create_conversation_memory(conversation_id: str, window_size: int = 5) -> ShortTermMemory:
    """
    Factory function to create short-term memory instance
    
    Args:
        conversation_id: Unique conversation identifier
        window_size: Number of exchanges to remember (default: 5)
        
    Returns:
        ShortTermMemory instance
    """
    return ShortTermMemory(
        conversation_id=conversation_id,
        window_size=window_size
    )