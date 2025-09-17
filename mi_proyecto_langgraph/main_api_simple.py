"""
FastAPI REST API Server - Versión Simple para Testing
Solo endpoints básicos sin importar LangGraph para probar conexión con frontend
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
import time

# =============================================================================
# MODELOS PYDANTIC BÁSICOS
# =============================================================================

class ChatRequest(BaseModel):
    """Request model para endpoint de chat"""
    message: str = Field(..., description="Mensaje del usuario")
    thread_id: Optional[str] = Field(None, description="ID de hilo de conversación")
    mode: Optional[str] = Field("basic", description="Modo de chat: basic, enhanced, web, advanced")

class ChatResponse(BaseModel):
    """Response model para endpoint de chat"""
    response: str = Field(..., description="Respuesta del bot")
    thread_id: Optional[str] = Field(None, description="ID del hilo")
    metadata: Optional[Dict[str, Any]] = Field(None, description="Metadata del procesamiento")

class BackendStatus(BaseModel):
    """Estado general del backend"""
    status: str = Field(..., description="Estado general: healthy, warning, error")
    message: str = Field(..., description="Mensaje descriptivo")
    version: str = Field(default="1.0.0-simple", description="Versión del backend")

# =============================================================================
# CONFIGURACIÓN FASTAPI
# =============================================================================

app = FastAPI(
    title="LangGraph Chat Backend API - Simple Test",
    description="API REST simple para probar conexión con frontend",
    version="1.0.0-simple",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configurar CORS para frontend Next.js
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:3001",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:3001"
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

# =============================================================================
# ENDPOINTS BÁSICOS
# =============================================================================

@app.get("/", summary="Root endpoint")
async def root():
    """Endpoint raíz con información básica"""
    return {
        "message": "LangGraph Chat Backend API - Simple Test",
        "version": "1.0.0-simple",
        "status": "running",
        "docs": "/docs",
        "note": "Esta es una versión simplificada para testing"
    }

@app.get("/health", summary="Health check básico")
async def health_check():
    """Health check simple"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0-simple"
    }

@app.post("/api/chat", response_model=ChatResponse, summary="Chat simulado")
async def chat_endpoint(request: ChatRequest):
    """
    Endpoint de chat simulado para probar conexión con frontend.
    Responde con mensajes predefinidos según el modo.
    """
    start_time = time.time()

    # Respuestas simuladas según el modo
    responses = {
        "basic": f"Hola! Recibí tu mensaje: '{request.message}'. Este es el modo básico.",
        "enhanced": f"¡Excelente! Tu mensaje '{request.message}' ha sido procesado con modo mejorado. ¿En qué más puedo ayudarte?",
        "web": f"He procesado tu consulta '{request.message}' con capacidades web. En una implementación completa, buscaría información actualizada para ti.",
        "advanced": f"Modo avanzado activado! Tu mensaje '{request.message}' seria procesado con todas las herramientas disponibles, incluyendo busqueda web y analisis completo."
    }

    response_text = responses.get(request.mode, responses["basic"])

    metadata = {
        "model": "claude-3-haiku-simulated",
        "mode": request.mode,
        "processing_time": time.time() - start_time,
        "simulated": True
    }

    return ChatResponse(
        response=response_text,
        thread_id=request.thread_id,
        metadata=metadata
    )

@app.get("/api/status", response_model=BackendStatus, summary="Estado del backend")
async def backend_status():
    """Estado simplificado del backend"""
    return BackendStatus(
        status="healthy",
        message="Backend simple funcionando correctamente. Conexión con frontend lista.",
        version="1.0.0-simple"
    )

@app.get("/api/tools/test", summary="Test herramientas simulado")
async def test_tools():
    """Test simulado de herramientas"""
    return {
        "message": "Test de herramientas - Modo Simulado",
        "timestamp": datetime.now().isoformat(),
        "results": {
            "tavily_search": {
                "status": "simulated",
                "message": "Búsqueda web funcionaría aquí"
            },
            "current_date": {
                "status": "working",
                "result": datetime.now().isoformat()
            }
        },
        "note": "Estas son respuestas simuladas. Implementación real pendiente."
    }

@app.get("/api/tools/date", summary="Fecha actual")
async def get_date():
    """Fecha actual real"""
    return {
        "date": datetime.now().isoformat(),
        "timestamp": datetime.now().isoformat(),
        "timezone": "Local"
    }

if __name__ == "__main__":
    import uvicorn

    print("Iniciando LangGraph Chat Backend API - Version Simple...")
    print("Documentacion disponible en: http://localhost:8000/docs")
    print("Frontend esperado en: http://localhost:3001")
    print("Esta es una version simplificada para testing de conexion")

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )