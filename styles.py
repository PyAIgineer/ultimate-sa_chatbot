"""
Styles - CSS and Design Elements for Ultimate Solutions Chatbot
All visual styling and CSS in one place
"""

# ============= COLOR PALETTE =============
COLORS = {
    # Primary Brand Colors
    "primary": "#1E3A8A",          # Deep blue (trust, professionalism)
    "primary_light": "#3B82F6",    # Light blue
    "primary_dark": "#1E40AF",     # Darker blue
    
    # Secondary Colors
    "secondary": "#059669",         # Green (growth, success)
    "secondary_light": "#10B981",   # Light green
    
    # Neutral Colors
    "background": "#F9FAFB",        # Light gray background
    "surface": "#FFFFFF",           # White surface
    "border": "#E5E7EB",           # Light border
    
    # Text Colors
    "text_primary": "#111827",      # Almost black
    "text_secondary": "#6B7280",    # Gray
    "text_light": "#9CA3AF",        # Light gray
    
    # Message Colors
    "user_message": "#EFF6FF",      # Light blue for user
    "ai_message": "#F0FDF4",        # Light green for AI
    
    # Status Colors
    "success": "#10B981",
    "warning": "#F59E0B",
    "error": "#EF4444",
    "info": "#3B82F6"
}


# ============= MAIN CSS =============
def get_main_css():
    """Returns the main CSS for the Streamlit app"""
    return f"""
    <style>
    /* ========== GLOBAL STYLES ========== */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    * {{
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    }}
    
    /* Hide Streamlit default elements */
    footer {{visibility: hidden;}}
    #MainMenu {{visibility: hidden;}}

    /*Keep header visible for sidebar toggle */
    
    /* Show sidebar toggle button */
    button[kind="header"] {{
        display: block !important;
    }}
    
    /* Main container */
    .stApp {{
        background: {COLORS['background']};
    }}
    
    .block-container {{
    # padding-top: 0 !important;
    max-width: 900px !important;  /* Add this */
    margin: 0 auto !important;     /* Add this */
    }}

    /* Main content area constraint */
    .main .block-container {{
        padding-left: 2rem !important;
        padding-right: 2rem !important;
    }}
    
    /* ========== SIDEBAR STYLES ========== */
    section[data-testid="stSidebar"] {{
        background: linear-gradient(180deg, {COLORS['primary']} 0%, {COLORS['primary_dark']} 100%);
        padding: 0;
        min-width: 250px !important;
    }}
    
    section[data-testid="stSidebar"] > div {{
        padding: 0rem 0.75rem 1rem 0.75rem;
    }}
    
    /* Sidebar text colors */
    section[data-testid="stSidebar"] * {{
        color: white !important;
    }}
    
    section[data-testid="stSidebar"] .stMarkdown {{
        color: white !important;
    }}
    
    /* ========== HEADER STYLES ========== */
    .app-header {{
        background: white;
        padding: 1rem 1.5rem;  /* Changed from 0.75rem */
        border-bottom: 2px solid {COLORS['border']};
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
        margin-bottom: 1rem;  /* Changed from 0 */
        display: block !important;  /* Add this */
        visibility: visible !important;  /* Add this */
    }}

    .app-header h1 {{
        color: {COLORS['primary']};
        font-size: 1.5rem;  /* Reduced from 1.75rem */
        font-weight: 700;
        margin: 0;
        padding: 0;
        line-height: 1.2;
    }}

    .app-header p {{
        color: {COLORS['text_secondary']};
        font-size: 0.875rem;  /* Slightly reduced */
        margin: 0.25rem 0 0 0;
        padding: 0;
        font-weight: 400;
        line-height: 1.2;
    }}
    
    /* ========== CHAT CONTAINER ========== */
    .chat-container {{
    background: white;
    border-radius: 8px;
    padding: 1.5rem;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
    margin-bottom: 1rem;
    max-height: calc(100vh - 300px);  /* Changed to dynamic height */
    overflow-y: auto;
    overflow-x: hidden; 
    }}
    /* ========== MESSAGE STYLES ========== */
    .message {{
        margin-bottom: 1.5rem;
        display: flex;
        align-items: flex-start;
        animation: slideIn 0.3s ease-out;
    }}
    
    @keyframes slideIn {{
        from {{
            opacity: 0;
            transform: translateY(10px);
        }}
        to {{
            opacity: 1;
            transform: translateY(0);
        }}
    }}
    
    .message-content {{
        max-width: 75%;
        padding: 0.75rem 1rem;
        border-radius: 8px;
        line-height: 1.5;
        word-wrap: break-word;
    }}
    
    /* User message */
    .user-message .message-content {{
        background: {COLORS['user_message']};
        border: 1px solid {COLORS['primary_light']};
        color: {COLORS['text_primary']};
        margin-left: auto;
        border-bottom-right-radius: 4px;
    }}
    
    /* AI message */
    .ai-message .message-content {{
        background: {COLORS['ai_message']};
        border: 1px solid {COLORS['secondary_light']};
        color: {COLORS['text_primary']};
        border-bottom-left-radius: 4px;
    }}
    
    .message-role {{
        font-size: 0.75rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-bottom: 0.5rem;
        color: {COLORS['text_secondary']};
    }}
    
    .user-message .message-role {{
        color: {COLORS['primary']};
        text-align: right;
    }}
    
    .ai-message .message-role {{
        color: {COLORS['secondary']};
    }}
    
    /* ========== AUDIO PLAYER STYLES ========== */
    .audio-container {{
        background: {COLORS['surface']};
        border: 1px solid {COLORS['border']};
        border-radius: 8px;
        padding: 0.5rem 0.75rem;
        margin-top: 0.5rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }}
    
    .audio-icon {{
        color: {COLORS['secondary']};
        font-size: 1.25rem;
    }}
    
    /* ========== CENTERED WELCOME CONTAINER ========== */
    .centered-container {{
        display: flex;
        flex-direction: column;
        justify-content: flex-start;
        align-items: center;
        padding: 1rem 1rem;
        max-width: 100%;
    }}
    
    .welcome-compact {{
        text-align: center;
        max-width: 600px;
        margin: 0 auto;
    }}
    
    .welcome-compact h2 {{
        color: {COLORS['primary']};
        font-size: 1.5rem;
        margin-bottom: 0.5rem;
        margin-top: 0;
    }}
    
    .welcome-compact p {{
        color: {COLORS['text_secondary']};
        font-size: 0.95rem;
        line-height: 1.5;
        margin-bottom: 1.5rem;
    }}
    
    /* ========== INPUT AREA STYLES ========== */
    .stTextInput {{
        max-width: 100% !important;
    }}

    .stTextInput > div > div > input {{
        border: 2px solid {COLORS['border']};
        border-radius: 8px;
        padding: 0.75rem 1rem;  /* Increased padding */
        font-size: 0.95rem;
        transition: all 0.2s;
    }}
    
    .stTextInput > div > div > input:focus {{
        border-color: {COLORS['primary']};
        box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
    }}
    
    /* ========== BUTTON STYLES ========== */
    .stButton > button {{
        background: {COLORS['primary']};
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.6rem 1.5rem;
        font-weight: 600;
        font-size: 0.95rem;
        transition: all 0.2s;
        cursor: pointer;
    }}
    
    .stButton > button:hover {{
        background: {COLORS['primary_dark']};
        box-shadow: 0 4px 12px rgba(30, 58, 138, 0.3);
        transform: translateY(-1px);
    }}
    
    .stButton > button:active {{
        transform: translateY(0);
    }}
    
    /* ========== INFO CARD STYLES ========== */
    .info-card {{
        background: white;
        border-radius: 6px;
        padding: 0.75rem;
        border-left: 3px solid {COLORS['primary']};
        margin-bottom: 0.75rem;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
    }}
    
    .info-card-title {{
        font-weight: 600;
        color: {COLORS['primary']};
        font-size: 0.85rem;
        margin-bottom: 0.4rem;
    }}
    
    .info-card-text {{
        color: {COLORS['text_secondary']};
        font-size: 0.8rem;
        line-height: 1.4;
    }}
    
    /* ========== SIDEBAR CONVERSATION LIST ========== */
    .conversation-item {{
        background: rgba(255, 255, 255, 0.1);
        border-radius: 6px;
        padding: 0.75rem;
        margin-bottom: 0.5rem;
        cursor: pointer;
        transition: all 0.2s;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }}
    
    .conversation-item:hover {{
        background: rgba(255, 255, 255, 0.2);
        transform: translateX(4px);
    }}
    
    .conversation-item-time {{
        font-size: 0.75rem;
        opacity: 0.8;
        margin-bottom: 0.25rem;
    }}
    
    .conversation-item-preview {{
        font-size: 0.85rem;
        opacity: 0.9;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }}
    
    /* ========== STATUS INDICATORS ========== */
    .status-badge {{
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 12px;
        font-size: 0.75rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }}
    
    .status-active {{
        background: {COLORS['success']};
        color: white;
    }}
    
    .status-info {{
        background: {COLORS['info']};
        color: white;
    }}
    
    /* ========== LOADING ANIMATION ========== */
    .loading-dots {{
        display: inline-block;
    }}
    
    .loading-dots span {{
        display: inline-block;
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: {COLORS['primary']};
        margin: 0 2px;
        animation: bounce 1.4s infinite ease-in-out both;
    }}
    
    .loading-dots span:nth-child(1) {{
        animation-delay: -0.32s;
    }}
    
    .loading-dots span:nth-child(2) {{
        animation-delay: -0.16s;
    }}
    
    @keyframes bounce {{
        0%, 80%, 100% {{
            transform: scale(0);
        }}
        40% {{
            transform: scale(1);
        }}
    }}

    /* ========== PERSONA SELECTION CARDS ========== */
    .stButton > button[kind="secondary"] {{
        background: white;
        color: {COLORS['text_primary']};
        border: 2px solid {COLORS['border']};
        border-radius: 12px;
        padding: 2rem 1.5rem;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s;
        cursor: pointer;
        height: 140px;
        white-space: pre-line;
        line-height: 1.6;
    }}
    
    .stButton > button[kind="secondary"]:hover {{
        background: {COLORS['primary']};
        color: white;
        border-color: {COLORS['primary']};
        transform: translateY(-4px);
        box-shadow: 0 8px 20px rgba(30, 58, 138, 0.2);
    }}
    
    /* ========== SIDEBAR BUTTONS - OVERRIDE PERSONA STYLES ========== */
    section[data-testid="stSidebar"] .stButton > button {{
        background: rgba(255, 255, 255, 0.1) !important;
        color: white !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
        border-radius: 8px !important;
        padding: 0.5rem 1rem !important;
        font-weight: 500 !important;
        font-size: 0.9rem !important;
        height: auto !important;
        white-space: normal !important;
        line-height: 1.4 !important;
        margin-bottom: 0.5rem !important;
    }}
    
    section[data-testid="stSidebar"] .stButton > button:hover {{
        background: rgba(255, 255, 255, 0.2) !important;
        border-color: rgba(255, 255, 255, 0.3) !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2) !important;
    }}

/* Remove the [kind="secondary"] selector - simpler approach */

    /* ========== RESPONSIVE DESIGN ========== */
    @media (max-width: 768px) {{
        .message-content {{
            max-width: 90%;
        }}
        
        .app-header h1 {{
            font-size: 1.5rem;
        }}
    }}
    
    /* ========== SCROLLBAR STYLES ========== */
    ::-webkit-scrollbar {{
        width: 8px;
        height: 8px;
    }}
    
    ::-webkit-scrollbar-track {{
        background: {COLORS['background']};
    }}
    
    ::-webkit-scrollbar-thumb {{
        background: {COLORS['border']};
        border-radius: 4px;
    }}
    
    ::-webkit-scrollbar-thumb:hover {{
        background: {COLORS['text_light']};
    }}
    </style>
    """


# ============= COMPONENT HTML TEMPLATES =============

def get_header_html():
    """Returns HTML for app header"""
    return f"""
    <div class="app-header">
        <h1> Nora - ERP Solutions Consultant</h1>
        <p>Ultimate Solutions | Serving businesses across the GCC since 2007</p>
    </div>
    """


def get_message_html(role: str, content: str):
    """Returns HTML for a chat message"""
    role_label = "You" if role == "user" else "Nora-Hassan"
    message_class = "user-message" if role == "user" else "ai-message"
    
    return f"""
    <div class="message {message_class}">
        <div style="width: 100%;">
            <div class="message-role">{role_label}</div>
            <div class="message-content">{content}</div>
        </div>
    </div>
    """


def get_info_card_html(title: str, text: str):
    """Returns HTML for info card"""
    return f"""
    <div class="info-card">
        <div class="info-card-title">{title}</div>
        <div class="info-card-text">{text}</div>
    </div>
    """


def get_status_badge_html(status: str, text: str):
    """Returns HTML for status badge"""
    return f"""
    <span class="status-badge status-{status}">{text}</span>
    """


def get_loading_html():
    """Returns HTML for loading animation"""
    return """
    <div class="loading-dots">
        <span></span>
        <span></span>
        <span></span>
    </div>
    """