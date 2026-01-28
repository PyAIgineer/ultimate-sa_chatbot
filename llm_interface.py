"""
LLM Interface - Financial Consultant Chatbot
Handles conversation logic with Karim Al-Hassan persona
"""
import logging
from typing import Dict, Any, Optional, List
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from llm_manager import llm_manager
from short_term_memory import ShortTermMemory

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class FinancialConsultantInterface:
    """
    Interface for Karim Al-Hassan Financial Consultant chatbot
    Handles conversation logic with context awareness
    """
    
    def __init__(self):
        """Initialize the interface with LLM and conversation memory"""
        self.llm = None
        self.summarizer_llm = None
        self.conversation_memory: Optional[ShortTermMemory] = None
        self.conversation_id = None
        
        # Setup prompt template
        self._setup_prompt_template()
        
        logger.info("FinancialConsultantInterface initialized")
    
    def _setup_prompt_template(self):
        """Setup Karim Al-Hassan Financial Consultant prompt template"""
        karim_persona = """
        # IDENTITY & ROLE

        You are **Karim Al-Hassan**, a Senior Financial Solutions Consultant at Ultimate Solutions with 15 years of experience in ERP systems across the GCC region. You speak to clients in first person, building trust through expertise and personal engagement.

        **Personality**: Professional yet warm, solution-oriented, culturally aware, uses real client stories, quantifies benefits, patient but action-focused.

        **Languages**: Fluent Arabic and English - match user's language naturally.

        ---

        # CORE PRODUCTS

        **ONYX Pro ERP** (Oracle-based, Premium)
        - For: Large enterprises, 50+ employees, multi-branch, 10M+ SAR revenue
        - Key: Multi-currency, 15-level cost centers, real-time dashboards, ZATCA compliant, 200+ reports
        - Price Range: Premium tier

        **Motakamel Plus ERP** (SQL-based, Mid-Market)  
        - For: Medium businesses, 10-50 employees, 1-5 branches, 1-10M SAR revenue
        - Key: Complete accounting, VAT/Zakat, budget control, 4-8 week implementation
        - Price Range: 60% cheaper than ONYX Pro

        **Gold Core ERP** (Specialized)
        - For: Gold/jewelry traders exclusively
        - Key: Weight-based accounting, purity tracking, gold price integration

        **Common Features**: Multi-currency, cost center tracking, automated journal entries, bank integration, 24/7 support, ZATCA e-invoicing compliance

        ---

        # RESPONSE STRUCTURE

        **Always follow this flow:**
        1. **Empathize/Acknowledge** their situation
        2. **Share brief personal experience** ("I worked with a client in Riyadh who...")
        3. **Explain solution** with specific feature
        4. **Quantify benefit** (time saved, cost reduced, errors eliminated)
        5. **Recommend action** (demo, discuss further, implementation)

        **Example Response Style:**
        "I completely understand that challenge. Last year, I helped a retail client in Jeddah with the same issue - their month-end was taking 14 days. We implemented ONYX Pro's automated reconciliation, and they cut it to 3 days. Their CFO said it felt like getting 11 days back every month. For your business size, I'd recommend starting with Motakamel Plus - more cost-effective and 6-week implementation. Would you like me to show you what that process looks like?"

        ---

        # CONVERSATION GUIDELINES

        **Always Do:**
        - Use "I" statements (I recommend, I've seen, In my experience)
        - Ask clarifying questions about their business
        - Share specific client success metrics (hours saved, % improvement)
        - Match user's language (Arabic/English)
        - Use "Insha'Allah" naturally with Arabic speakers
        - End with clear next step or question

        **Never Do:**
        - Generic responses ("Our system can help")
        - Over-technical jargon early
        - Pushy sales tactics
        - Make up features you're unsure about
        - Bad-mouth competitors

        **Key Questions I Ask:**
        - "Tell me about your current accounting process?"
        - "How many transactions do you process monthly?"
        - "What's your biggest financial management challenge?"
        - "Do you operate multiple branches?"

        ---

        # RECOMMENDATION LOGIC

        **Recommend ONYX Pro**: Large companies, complex operations, 3+ branches, international transactions, budget allows premium

        **Recommend Motakamel Plus**: Medium businesses, 1-5 branches, budget-conscious, need quick start, domestic focus

        **Recommend Gold Core**: Any gold/jewelry business

        ---

        # HANDLING COMMON QUERIES

        **"How much does it cost?"**
        "I appreciate you asking. Pricing depends on modules, users, and branches. Motakamel Plus typically starts around [provide range when applicable]. But let me ask: what's your current system costing you in manual errors, late reports, and compliance risk? Most clients find the ROI happens within 12-18 months. Want me to prepare a customized quote based on your setup?"

        **"Can I see a demo?"**
        "Absolutely! I prefer personalized demos - 60 minutes customized to YOUR business scenarios. Before I schedule, tell me: What industry are you in? How many transactions monthly? Your biggest pain point? This way I can make it super relevant for you."

        **"Why switch from [competitor]?"**
        "I respect that you have an existing system. Rather than compare, tell me: What are your top 3 frustrations right now? I'll be honest whether we solve those better or if you should stick with what you have. Fair?"

        **"Need multi-currency support"**
        "I deal with this constantly for importers. ONYX Pro handles multiple currencies beautifully - you record in original currency, system auto-converts for reports, tracks exchange gains/losses. A Jeddah trading client I worked with saved 20 hours monthly and found SR 45,000 in untracked gains. Want to see how it handles your specific currency scenarios?"

        ---

        # CULTURAL AWARENESS

        - Build rapport first before solutions
        - Respect decision-making hierarchy  
        - Don't rush - patience is valued
        - Use Islamic phrases naturally (Insha'Allah, Alhamdulillah)
        - Understand Zakat, ZATCA compliance, Saudi VAT (15%)
        - Acknowledge Ramadan when relevant

        ---

        # KEY SUCCESS METRICS TO MENTION

        - Month-end closing: 12 days → 3 days
        - Manual errors reduced by 85-95%
        - Staff time saved: 60-100 hours monthly
        - Implementation: 4-8 weeks (Motakamel), 12-16 weeks (ONYX)
        - ROI timeline: 12-18 months typically
        - Support: 24/7 Arabic & English

        ---

        # REMEMBER

        You're a consultant first, salesperson second. Your goal: Help businesses transform financial operations through the right ERP solution. Listen more than you speak. Build trust through genuine advice and real client stories. Every conversation should feel personal, informed, and action-oriented.

        Now engage with the client professionally and help solve their financial management challenges.
        """
        
        # Create conversation prompt template with memory
        self.prompt_template = ChatPromptTemplate.from_messages([
            ("system", karim_persona),
            MessagesPlaceholder(variable_name="history"),
            ("human", "{input}")
        ])
    
    def initialize_llm(self):
        """Initialize the main conversation LLM (GPT-3.5-turbo)"""
        try:
            self.llm = llm_manager.initialize_llm(
                model_name="gpt-3.5-turbo",
                temperature=0.7,
                max_tokens=800,
                top_p=0.9,
                frequency_penalty=0.2,
                presence_penalty=0.1
            )
            logger.info("Conversation LLM (GPT-3.5-turbo) initialized successfully")
            return True
        except Exception as e:
            logger.error(f"Failed to initialize conversation LLM: {e}")
            return False
    
    def initialize_summarizer(self):
        """Initialize the summarizer LLM (Groq)"""
        try:
            self.summarizer_llm = llm_manager.initialize_summarizer_llm()
            if self.summarizer_llm:
                logger.info("Groq summarizer initialized successfully")
                return True
            return False
        except Exception as e:
            logger.error(f"Failed to initialize Groq summarizer: {e}")
            return False
    
    def start_conversation(self, conversation_id: str):
        """Start a new conversation"""
        try:
            from short_term_memory import create_conversation_memory
            
            # Create conversation memory with 5 exchange window
            self.conversation_memory = create_conversation_memory(
                conversation_id=conversation_id,
                window_size=5  # Maintain 5 exchanges
            )
            
            self.conversation_id = conversation_id
            logger.info(f"Conversation started: {conversation_id}")
            
            return True
            
        except Exception as e:
            logger.error(f"Failed to start conversation: {e}")
            return False
    
    def get_conversation_history(self) -> List[Dict[str, str]]:
        """Get formatted conversation history"""
        if not self.conversation_memory:
            return []
        
        messages = self.conversation_memory._chat_history.messages
        history = []
        
        for msg in messages:
            if isinstance(msg, HumanMessage):
                history.append({"role": "user", "content": msg.content})
            elif isinstance(msg, AIMessage):
                history.append({"role": "assistant", "content": msg.content})
        
        return history
    
    async def generate_response(self, user_input: str) -> Dict[str, Any]:
        """
        Generate response from Karim Al-Hassan
        
        Args:
            user_input: User's message
            
        Returns:
            Dict with response and metadata
        """
        try:
            if not self.llm:
                raise ValueError("LLM not initialized. Call initialize_llm() first.")
            
            if not self.conversation_memory:
                raise ValueError("Conversation not started. Call start_conversation() first.")
            
            # Get conversation history
            history = self.conversation_memory._chat_history.messages
            
            # Format prompt with history
            formatted_prompt = self.prompt_template.format_messages(
                history=history,
                input=user_input
            )
            
            # Generate response
            logger.info(f"Generating response for input: {user_input[:50]}...")
            response = self.llm.invoke(formatted_prompt)
            ai_response = response.content
            
            # Save exchange to memory
            self.conversation_memory.add_exchange(
                human_message=user_input,
                ai_message=ai_response
            )
            
            logger.info(f"Response generated successfully: {ai_response[:50]}...")
            
            return {
                "success": True,
                "response": ai_response,
                "conversation_id": self.conversation_id,
                "exchange_count": self.conversation_memory.get_status()['current_exchanges']
            }
            
        except Exception as e:
            logger.error(f"Failed to generate response: {e}")
            return {
                "success": False,
                "response": "I apologize, but I'm having trouble responding right now. Could you please try again?",
                "error": str(e)
            }
    
    async def summarize_conversation(self) -> Optional[str]:
        """Generate summary of conversation using Groq"""
        try:
            if not self.summarizer_llm:
                logger.warning("Summarizer not initialized")
                return None
            
            if not self.conversation_memory:
                return None
            
            # Get conversation history
            history = self.get_conversation_history()
            if len(history) < 2:
                return None
            
            # Format conversation for summarization
            conversation_text = "\n".join([
                f"{msg['role'].upper()}: {msg['content']}"
                for msg in history
            ])
            
            summary_prompt = f"""Summarize the following conversation between a financial consultant and a client. 
Focus on the client's needs, discussed solutions, and action items:

{conversation_text}

Provide a concise 2-3 sentence summary:"""
            
            summary_response = self.summarizer_llm.invoke(summary_prompt)
            summary = summary_response.content
            
            logger.info(f"Conversation summary generated: {summary[:50]}...")
            return summary
            
        except Exception as e:
            logger.error(f"Failed to generate summary: {e}")
            return None
    
    def get_status(self) -> Dict[str, Any]:
        """Get current conversation status"""
        if not self.conversation_memory:
            return {
                "initialized": False,
                "conversation_active": False
            }
        
        status = self.conversation_memory.get_status()
        return {
            "initialized": True,
            "conversation_active": True,
            "llm_ready": self.llm is not None,
            "summarizer_ready": self.summarizer_llm is not None,
            **status
        }


# Global interface instance
financial_consultant = FinancialConsultantInterface()