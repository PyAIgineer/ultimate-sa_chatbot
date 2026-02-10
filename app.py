"""
Streamlit UI - Financial Consultant Chatbot
Main application with full backend integration
"""
import streamlit as st
import asyncio
import uuid
from datetime import datetime
from pathlib import Path
from PIL import Image

# Import backend modules
from src.llm_interface import financial_consultant
from src.voice_manager import voice_manager

# Import styles
from styles import (
    get_main_css, 
    get_header_html, 
    get_message_html,
    get_info_card_html,
    get_status_badge_html,
    get_loading_html,
    COLORS
)


# ============= PAGE CONFIGURATION =============
# st.set_page_config(
#     page_title="Karim Al-Hassan - ERP Consultant | Ultimate Solutions",
#     page_icon="🤝",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )
st.set_page_config(
    page_title="Nora - ERP Consultant | Ultimate Solutions",
    page_icon=Image.open("assets/page_icon.png"),
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============= SESSION STATE INITIALIZATION =============
def initialize_session_state():
    """Initialize all session state variables"""
    
    # Conversation ID (unique per session)
    if 'conversation_id' not in st.session_state:
        st.session_state.conversation_id = f"conv_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:8]}"
    
    # Chat history for display
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    
    # Backend initialization status
    if 'backend_initialized' not in st.session_state:
        st.session_state.backend_initialized = False
    
    # Voice settings
    if 'voice_enabled' not in st.session_state:
        st.session_state.voice_enabled = True
    
    # Loading state
    if 'is_loading' not in st.session_state:
        st.session_state.is_loading = False
    
    # Stats
    if 'total_exchanges' not in st.session_state:
        st.session_state.total_exchanges = 0

    # Pending message handling
    if 'pending_message' not in st.session_state:
        st.session_state.pending_message = None

    if 'persona_selected' not in st.session_state:
        st.session_state.persona_selected = False
    
    if 'active_persona' not in st.session_state:
        st.session_state.active_persona = None


# ============= BACKEND INITIALIZATION =============
def initialize_backend():
    """Initialize LLM and conversation backend"""
    try:
        with st.spinner("🔧 Initializing AI consultant..."):
            # Initialize LLM
            if not financial_consultant.initialize_llm():
                st.error("❌ Failed to initialize conversation AI")
                return False
            
            # Initialize summarizer (optional)
            financial_consultant.initialize_summarizer()
            
            # Start conversation with memory
            if not financial_consultant.start_conversation(
                conversation_id=st.session_state.conversation_id
            ):
                st.error("❌ Failed to start conversation")
                return False
            
            st.session_state.backend_initialized = True
            return True
            
    except Exception as e:
        st.error(f"❌ Backend initialization error: {str(e)}")
        return False


# ============= ASYNC WRAPPER =============
def run_async(coro):
    """Wrapper to run async functions in Streamlit"""
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    try:
        return loop.run_until_complete(coro)
    finally:
        loop.close()


# ============= CHAT FUNCTIONS =============
async def generate_response_async(user_input: str):
    """Generate AI response asynchronously"""
    try:
        # Generate text response
        response_data = await financial_consultant.generate_response(user_input)
        
        if not response_data['success']:
            return {
                'success': False,
                'error': response_data.get('error', 'Unknown error')
            }
        
        ai_response = response_data['response']
        
        # Generate voice if enabled
        audio_file = None
        if st.session_state.voice_enabled:
            audio_file = await voice_manager.text_to_speech(
                text=ai_response,
                language='auto'
            )
        
        return {
            'success': True,
            'response': ai_response,
            'audio_file': audio_file,
            'exchange_count': response_data.get('exchange_count', 0)
        }
        
    except Exception as e:
        return {
            'success': False,
            'error': str(e)
        }


def process_user_message(user_input: str):
    """Process user message and get AI response"""
    if not user_input.strip():
        return
    
    # Add user message to chat history
    st.session_state.messages.append({
        'role': 'user',
        'content': user_input,
        'timestamp': datetime.now()
    })
    
    # Set loading state
    st.session_state.is_loading = True
    
   # Generate response
    result = run_async(generate_response_async(user_input))
    
    if result['success']:
        # Add AI response to chat history
        st.session_state.messages.append({
            'role': 'assistant',
            'content': result['response'],
            'audio_file': result.get('audio_file'),
            'timestamp': datetime.now()
        })
        
        # Update exchange count
        st.session_state.total_exchanges = result.get('exchange_count', 0)
    else:
        st.error(f"Error: {result.get('error', 'Failed to generate response')}")
    
    # Clear loading state
    st.session_state.is_loading = False


# ============= UI COMPONENTS =============
def render_sidebar():
    """Render simplified sidebar with company info and key actions"""
    with st.sidebar:
        # Company branding
        st.markdown("""
        <div style='text-align: center; padding: 0.75rem 0; border-bottom: 1px solid rgba(255,255,255,0.2); margin-bottom: 1rem;'>
            <h2 style='color: white; margin: 0; font-size: 1.35rem; font-weight: 600;'>Ultimate Solutions </h2>
            <p style='color: rgba(255,255,255,0.85); margin: 0.25rem 0 0 0; font-size: 0.8rem;'>Est. 2007 | Jeddah, KSA</p>
        </div>
        """, unsafe_allow_html=True)
        
        # New Conversation button
        if st.button(" New Conversation", use_container_width=True, key="new_conv"):
            st.session_state.messages = []
            st.session_state.conversation_id = f"conv_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:8]}"
            st.session_state.total_exchanges = 0
            financial_consultant.start_conversation(st.session_state.conversation_id)
            st.rerun()
        
        # Spacer to push summary to bottom
        st.markdown("<div style='flex-grow: 1; min-height: 200px;'></div>", unsafe_allow_html=True)
        
        # Summary button at bottom
        st.markdown("---")
        if st.button(" Get Summary", use_container_width=True, key="summary_btn"):
            with st.spinner("Generating summary..."):
                summary = run_async(financial_consultant.summarize_conversation())
                if summary:
                    st.success("Summary:")
                    st.info(summary)
                else:
                    st.warning("Not enough conversation to summarize yet.")


# FUNCTION FOR SELECTION CARDS
def render_persona_selection():
    """Render persona selection cards"""
    st.markdown("<div style='margin: 2rem 0;'></div>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2, gap="large")
    
    with col1:
        if st.button(
            "I'm New Here\n\nExplore ERP solutions for my business",
            key="btn_new",
            use_container_width=True,
            type="secondary"
        ):
            st.session_state.persona_selected = True
            st.session_state.active_persona = 'Nora'
            financial_consultant.set_persona('Nora')
            st.rerun()
    
    with col2:
        if st.button(
            "Existing Customer\n\nGet help with my current system",
            key="btn_existing",
            use_container_width=True,
            type="secondary"
        ):
            st.session_state.persona_selected = True
            st.session_state.active_persona = 'layla'
            financial_consultant.set_persona('layla')
            st.rerun()

# MODIFY render_welcome_message()
def render_welcome_message():
    """Render compact centered welcome message"""
    import base64
    
    try:
        with open("assets/page_icon.png", "rb") as f:
            img_data = base64.b64encode(f.read()).decode()
        img_tag = f'<img src="data:image/png;base64,{img_data}" style="width: 100px; height: 40px; vertical-align: middle; margin-right: 8px;">'
    except:
        img_tag = "🤝"
    
    # CHANGE THIS SECTION
    if st.session_state.active_persona == 'layla':
        welcome_text = """
        I'm <b>Layla</b>, your Business Developement Manager. 
        I'm here to help you get the most from your Ultimate Solutions ERP system.
        """
    else:
        welcome_text = """
        I'm <b>Nora</b>, your ERP consultant with 15 years of experience across the GCC region. 
        Tell me about your business needs, and I'll guide you to the perfect financial management solution.
        """
    
    st.markdown(f"""
    <div class='welcome-compact'>
        <h2>{img_tag} Welcome to Ultimate Solutions</h2>
        <p>{welcome_text}</p>
    </div>
    """, unsafe_allow_html=True)


def render_chat_messages():
    """Render all chat messages"""
    for message in st.session_state.messages:
        st.markdown(
            get_message_html(message['role'], message['content']),
            unsafe_allow_html=True
        )
        
        # Render audio player if available
        if message['role'] == 'assistant' and message.get('audio_file'):
            st.audio(message['audio_file'], format='audio/mp3')


def render_input_area():
    """Render user input area"""
    # Use form for Enter key submission
    with st.form(key='chat_form', clear_on_submit=True):
        col1, col2 = st.columns([5, 1])
        
        with col1:
            user_input = st.text_input(
                "Message",
                key="user_input_field",
                placeholder="Type your message here... (e.g., 'I need an ERP system for my business')",
                label_visibility="collapsed"
            )
        
        with col2:
            send_button = st.form_submit_button("Send", use_container_width=True, type="primary")
        
        # Process message on submit (Enter or button click)
        if send_button and user_input:
            # Set loading state and trigger rerun
            st.session_state.pending_message = user_input
            st.session_state.is_loading = True
            st.rerun()

# ============= MAIN APP =============
def main():
    """Main application logic"""
    
    # Initialize session state
    initialize_session_state()
    # Apply CSS
    st.markdown(get_main_css(), unsafe_allow_html=True)
    # Render sidebar
    render_sidebar()
    
    # Initialize backend on first run
    if not st.session_state.backend_initialized:
        if not initialize_backend():
            st.error("Failed to initialize backend. Please refresh the page.")
            st.stop()
        else:
            st.success("✅ AI Consultant ready!")
            st.rerun()

    # Process pending message if exists
    if st.session_state.pending_message:
        pending = st.session_state.pending_message
        st.session_state.pending_message = None
        process_user_message(pending)
        st.rerun()
    
    # Render header
    st.markdown(get_header_html(), unsafe_allow_html=True)
    
    # Main chat area - different layout based on conversation state
    if len(st.session_state.messages) == 0:
        # Show selection cards if persona not selected
        if not st.session_state.persona_selected:
            st.markdown("""
            <div style='text-align: center; margin-bottom: 2rem;'>
                <h2 style='color: #1E3A8A; margin-bottom: 0.5rem;'>How can I help you today?</h2>
                <p style='color: #6B7280;'>Choose one to get started</p>
            </div>
            """, unsafe_allow_html=True)
            render_persona_selection()
        else:
            # Show welcome message after selection
            render_welcome_message()
            st.markdown("</div>", unsafe_allow_html=True)
            render_input_area()
    else:
        # Existing chat rendering
        chat_container = st.container()
        with chat_container:
            render_chat_messages()
            if st.session_state.is_loading:
                persona_name = "Layla" if st.session_state.active_persona == 'layla' else "Nora"
                st.markdown(f"""
                <div style='padding: 0.5rem; text-align: center;'>
                    <span style='color: {COLORS['text_secondary']};'>{persona_name} is thinking...</span>
                    {get_loading_html()}
                </div>
                """, unsafe_allow_html=True)
        
        st.markdown("<div style='margin-top: 1rem;'></div>", unsafe_allow_html=True)
        render_input_area()


# ============= RUN APP =============
if __name__ == "__main__":
    main()