""" FastAPI Backend - Financial Consultant Chatbot
Provides REST API endpoints for the chatbot system  """
import os
from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from typing import Optional
import uuid
import logging
from datetime import datetime
from pathlib import Path
from contextlib import asynccontextmanager
import asyncio

# Import custom modules
from llm_manager import llm_manager 
from llm_interface import financial_consultant
from voice_manager import voice_manager

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Startup event
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    logger.info("=" * 60)
    logger.info("Financial Consultant Chatbot API - Starting...")
    logger.info("=" * 60)
    
    try:
        logger.info(" Initializing GPT-3.5-turbo...")
        if not financial_consultant.initialize_llm():
            logger.error("Failed to initialize conversation LLM")
            raise Exception("LLM initialization failed")
        logger.info("Conversation LLM initialized")
        
        logger.info(" Initializing Groq summarizer...")
        if financial_consultant.initialize_summarizer():
            logger.info("Groq summarizer initialized")
        else:
            logger.warning(" Groq summarizer not available")
        
        logger.info(" Checking voice manager...")
        voice_info = voice_manager.get_info()
        logger.info(f" Voice manager ready - Audio files: {voice_info['audio_files_count']}")
        
        logger.info("\n API Server ready!\n")
        
    except Exception as e:
        logger.error(f"❌ Startup failed: {e}")
        raise
    
    yield
    
    # Shutdown (optional cleanup)
    logger.info("Shutting down...")

# Initialize FastAPI app
app = FastAPI(
    title="Financial Consultant Chatbot API",
    description="API for Ultimate Solution's Financial Consultant Chatbot",
    version="1.0.0",
    lifespan=lifespan
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure this based on your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage for active conversations
active_conversations = {}


# Pydantic models for request/response
class InitializeRequest(BaseModel):
    session_id: Optional[str] = None
    
class MessageRequest(BaseModel):
    session_id: str
    message: str
    generate_voice: bool = True
    voice_language: str = 'auto'
    
class MessageResponse(BaseModel):
    success: bool
    response: Optional[str] = None
    audio_file: Optional[str] = None
    conversation_id: Optional[str] = None
    exchange_count: Optional[int] = None
    error: Optional[str] = None

class SummaryRequest(BaseModel):
    session_id: str

class StatusResponse(BaseModel):
    session_id: str
    conversation_id: str
    current_exchanges: int
    current_messages: int
    llm_ready: bool
    summarizer_ready: bool
    voice_ready: bool

# API Endpoints
@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "running",
        "service": "Financial Consultant Chatbot API",
        "consultant": "Karim Al-Hassan",
        "company": "Ultimate Solutions"
    }

@app.get("/health")
async def health_check():
    """Detailed health check"""
    return {
        "status": "healthy",
        "llm_ready": financial_consultant.llm_manager.is_initialized(),
        "summarizer_ready": financial_consultant.llm_manager.is_summarizer_initialized(),
        "timestamp": datetime.now().isoformat()
    }

@app.post("/conversation/initialize")
async def initialize_conversation(request: InitializeRequest):
    """
    Initialize a new conversation session
    Returns session_id and conversation_id
    """
    try:
        # Generate session ID if not provided
        session_id = request.session_id or str(uuid.uuid4())
        conversation_id = f"conv_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{session_id[:8]}"
        
        # Start conversation with memory
        if not financial_consultant.start_conversation(conversation_id=conversation_id):
            raise HTTPException(status_code=500, detail="Failed to start conversation")
        
        # Store in active conversations
        active_conversations[session_id] = {
            "conversation_id": conversation_id,
            "created_at": datetime.now().isoformat()
        }
        
        logger.info(f" New conversation initialized: {conversation_id}")
        
        return {
            "success": True,
            "session_id": session_id,
            "conversation_id": conversation_id,
            "message": "Conversation initialized successfully"
        }
        
    except Exception as e:
        logger.error(f"❌ Initialization error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/conversation/message", response_model=MessageResponse)
async def send_message(request: MessageRequest):
    """
    Send a message and get response
    Optionally generates voice response
    """
    try:
        # Validate session
        if request.session_id not in active_conversations:
            raise HTTPException(status_code=404, detail="Session not found. Please initialize conversation first.")
        
        conversation_info = active_conversations[request.session_id]
        
        # Generate text response
        logger.info(f"💬 User [{request.session_id[:8]}]: {request.message}")
        response_data = await financial_consultant.generate_response(request.message)
        
        if not response_data['success']:
            return MessageResponse(
                success=False,
                error=response_data.get('error', 'Failed to generate response')
            )
        
        ai_response = response_data['response']
        logger.info(f"Nora: {ai_response[:100]}...")
        
        # Generate voice if requested
        audio_file = None
        if request.generate_voice:
            try:
                voice_result = await voice_manager.text_to_speech(
                    text=ai_response,
                    language=request.voice_language
                )
                if voice_result:
                    audio_file = os.path.basename(voice_result) 
                    logger.info(f" Voice generated: {audio_file}")
            except Exception as voice_error:
                logger.warning(f"⚠️ Voice generation failed: {voice_error}")
        
        return MessageResponse(
            success=True,
            response=ai_response,
            audio_file=audio_file,
            conversation_id=conversation_info['conversation_id'],
            exchange_count=response_data.get('exchange_count', 0)
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"❌ Message processing error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/conversation/summary")
async def get_summary(request: SummaryRequest):
    """Get conversation summary"""
    try:
        # Validate session
        if request.session_id not in active_conversations:
            raise HTTPException(status_code=404, detail="Session not found")
        
        summary = await financial_consultant.summarize_conversation()
        
        return {
            "success": True,
            "summary": summary if summary else "No summary available yet",
            "session_id": request.session_id
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"❌ Summary generation error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/conversation/status/{session_id}", response_model=StatusResponse)
async def get_status(session_id: str):
    """Get conversation status"""
    try:
        # Validate session
        if session_id not in active_conversations:
            raise HTTPException(status_code=404, detail="Session not found")
        
        conversation_info = active_conversations[session_id]
        status = financial_consultant.get_status()
        
        return StatusResponse(
            session_id=session_id,
            conversation_id=conversation_info['conversation_id'],
            current_exchanges=status.get('current_exchanges', 0),
            current_messages=status.get('current_messages', 0),
            llm_ready=status.get('llm_ready', False),
            summarizer_ready=status.get('summarizer_ready', False),
            voice_ready=True
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"❌ Status retrieval error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/audio/{filename}")
async def get_audio_file(filename: str):
    """Serve audio files"""
    try:
        # Construct audio file path
        current_dir = os.path.dirname(os.path.abspath(__file__))
        root_dir = os.path.dirname(current_dir)
        audio_dir = Path(root_dir) / "audio_output"
        audio_file = audio_dir / filename
        
        if not audio_file.exists():
            raise HTTPException(status_code=404, detail="Audio file not found")
        
        return FileResponse(
            path=audio_file,
            media_type="audio/mpeg",
            filename=filename
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"❌ Audio retrieval error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/conversation/{session_id}")
async def end_conversation(session_id: str):
    """End and cleanup conversation"""
    try:
        if session_id in active_conversations:
            del active_conversations[session_id]
            logger.info(f" Conversation ended: {session_id}")
            return {
                "success": True,
                "message": "Conversation ended successfully"
            }
        else:
            raise HTTPException(status_code=404, detail="Session not found")
            
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"❌ Cleanup error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/conversations/active")
async def list_active_conversations():
    """List all active conversations"""
    return {
        "count": len(active_conversations),
        "sessions": [
            {
                "session_id": sid,
                "conversation_id": info['conversation_id'],
                "created_at": info['created_at']
            }
            for sid, info in active_conversations.items()
        ]
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)