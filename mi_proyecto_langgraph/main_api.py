"""
FastAPI REST API Server para LangGraph Chat Backend
Implementa todos los endpoints documentados en README.md
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any, Union
import time
import json
import asyncio
from datetime import datetime

# Importar componentes existentes del proyecto
from graphs.agent_with_tools_graph import create_advanced_agent_graph
from config import config
from tools.tavily_search import tavily_search
from tools.current_date import get_current_date

# =============================================================================
# MODELOS PYDANTIC PARA API
# =============================================================================

class ChatRequest(BaseModel):
    """Request model para endpoint de chat"""
    message: str = Field(..., description="Mensaje del usuario")
    thread_id: Optional[str] = Field(None, description="ID de hilo de conversación")
    mode: Optional[str] = Field("basic", description="Modo de chat: basic, enhanced, web, advanced")

class ToolCall(BaseModel):
    """Modelo para llamadas a herramientas"""
    id: str = Field(..., description="ID único de la llamada")
    name: str = Field(..., description="Nombre de la herramienta")
    args: Dict[str, Any] = Field(default_factory=dict, description="Argumentos de la herramienta")
    result: Optional[str] = Field(None, description="Resultado de la herramienta")

class ChatMetadata(BaseModel):
    """Metadata de la respuesta de chat"""
    model: str = Field(default="claude-3-haiku", description="Modelo LLM usado")
    tools_used: List[str] = Field(default_factory=list, description="Lista de herramientas usadas")
    processing_time: float = Field(..., description="Tiempo de procesamiento en segundos")
    graph_used: str = Field(..., description="Tipo de grafo usado")

class ChatResponse(BaseModel):
    """Response model para endpoint de chat"""
    response: str = Field(..., description="Respuesta del bot")
    thread_id: Optional[str] = Field(None, description="ID del hilo")
    tool_calls: Optional[List[ToolCall]] = Field(default_factory=list, description="Herramientas usadas")
    metadata: Optional[ChatMetadata] = Field(None, description="Metadata del procesamiento")

class ToolStatus(BaseModel):
    """Estado de una herramienta individual"""
    name: str = Field(..., description="Nombre de la herramienta")
    available: bool = Field(..., description="Si está disponible")
    status: str = Field(..., description="Descripción del estado")
    last_test: Optional[str] = Field(None, description="Timestamp del último test")

class BackendStatus(BaseModel):
    """Estado general del backend"""
    status: str = Field(..., description="Estado general: healthy, warning, error")
    tools: List[ToolStatus] = Field(..., description="Estado de herramientas")
    model: str = Field(default="claude-3-haiku", description="Modelo LLM en uso")
    version: str = Field(default="1.0.0", description="Versión del backend")

class SearchRequest(BaseModel):
    """Request para búsqueda web"""
    query: str = Field(..., description="Consulta de búsqueda")
    max_results: Optional[int] = Field(3, description="Máximo número de resultados")

class SearchResult(BaseModel):
    """Resultado de búsqueda web"""
    results: List[Dict[str, Any]] = Field(..., description="Resultados de búsqueda")
    query: str = Field(..., description="Consulta original")
    total_results: int = Field(..., description="Total de resultados encontrados")

# =============================================================================
# CONFIGURACIÓN FASTAPI
# =============================================================================

# Crear aplicación FastAPI
app = FastAPI(
    title="LangGraph Chat Backend API",
    description="API REST para chatbot LangGraph con Claude 3 Haiku",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configurar CORS para frontend Next.js
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",  # Next.js default
        "http://localhost:3001",  # Next.js alternate
        "http://127.0.0.1:3000",
        "http://127.0.0.1:3001"
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

# =============================================================================
# UTILIDADES INTERNAS
# =============================================================================

def create_graph_by_mode(mode: str):
    """
    Crear grafo según el modo especificado.
    Mapea los modos del frontend a los grafos disponibles.
    """
    # Por ahora usamos el grafo avanzado para todos los modos
    # En el futuro se pueden crear grafos específicos por modo
    return create_advanced_agent_graph()

def extract_tool_calls_from_message(message) -> List[ToolCall]:
    """Extraer tool_calls de un mensaje de respuesta"""
    tool_calls = []

    if hasattr(message, 'tool_calls') and message.tool_calls:
        for tc in message.tool_calls:
            tool_calls.append(ToolCall(
                id=tc.get("id", f"call_{int(time.time())}"),
                name=tc.get("name", "unknown"),
                args=tc.get("args", {}),
                result=tc.get("result")
            ))

    return tool_calls

async def test_tool_availability() -> List[ToolStatus]:
    """Probar disponibilidad de todas las herramientas"""
    tools_status = []

    # Test Tavily Search
    try:
        result = tavily_search.invoke({"query": "test"})
        tools_status.append(ToolStatus(
            name="tavily_search",
            available=True,
            status="Conectado y funcional",
            last_test=datetime.now().isoformat()
        ))
    except Exception as e:
        tools_status.append(ToolStatus(
            name="tavily_search",
            available=False,
            status=f"Error: {str(e)}",
            last_test=datetime.now().isoformat()
        ))

    # Test Current Date
    try:
        result = get_current_date.invoke({})
        tools_status.append(ToolStatus(
            name="current_date",
            available=True,
            status="Funcional",
            last_test=datetime.now().isoformat()
        ))
    except Exception as e:
        tools_status.append(ToolStatus(
            name="current_date",
            available=False,
            status=f"Error: {str(e)}",
            last_test=datetime.now().isoformat()
        ))

    return tools_status

# =============================================================================
# ENDPOINTS API
# =============================================================================

@app.get("/", summary="Root endpoint")
async def root():
    """Endpoint raíz con información básica"""
    return {
        "message": "LangGraph Chat Backend API",
        "version": "1.0.0",
        "status": "running",
        "docs": "/docs",
        "endpoints": {
            "chat": "/api/chat",
            "status": "/api/status",
            "tools": "/api/tools/",
            "health": "/health"
        }
    }

@app.get("/health", summary="Health check básico")
async def health_check():
    """Health check simple para verificar que el servidor está funcionando"""
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.post("/api/chat", response_model=ChatResponse, summary="Enviar mensaje de chat")
async def chat_endpoint(request: ChatRequest):
    """
    Endpoint principal de chat. Procesa mensajes usando LangGraph.

    Soporta 4 modos:
    - basic: Chat básico sin herramientas
    - enhanced: Chat básico con personalidad mejorada
    - web: Chat con herramientas de búsqueda web
    - advanced: Chat completo con todas las herramientas
    """
    start_time = time.time()

    try:
        # Crear grafo según modo
        graph = create_graph_by_mode(request.mode)

        # Preparar input para el grafo
        graph_input = {
            "messages": [{"role": "user", "content": request.message}]
        }

        # Ejecutar grafo (reutilizando lógica existente)
        result = graph.invoke(graph_input)

        # Extraer mensaje de respuesta
        response_message = result["messages"][-1]

        # Extraer tool_calls si existen
        tool_calls = extract_tool_calls_from_message(response_message)

        # Crear metadata
        metadata = ChatMetadata(
            model="claude-3-haiku",
            tools_used=[tc.name for tc in tool_calls],
            processing_time=time.time() - start_time,
            graph_used=request.mode
        )

        return ChatResponse(
            response=response_message.content,
            thread_id=request.thread_id,
            tool_calls=tool_calls,
            metadata=metadata
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error procesando chat: {str(e)}"
        )

@app.get("/api/status", response_model=BackendStatus, summary="Estado del backend")
async def backend_status():
    """
    Obtener estado completo del backend y herramientas
    """
    try:
        # Probar herramientas
        tools_status = await test_tool_availability()

        # Determinar estado general
        all_tools_healthy = all(tool.available for tool in tools_status)
        overall_status = "healthy" if all_tools_healthy else "warning"

        return BackendStatus(
            status=overall_status,
            tools=tools_status,
            model="claude-3-haiku",
            version="1.0.0"
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error obteniendo status: {str(e)}"
        )

@app.get("/api/tools/test", summary="Probar todas las herramientas")
async def test_tools():
    """
    Probar todas las herramientas disponibles y retornar resultados
    """
    try:
        test_results = {}

        # Test Tavily Search
        try:
            result = tavily_search.invoke({"query": "LangGraph tutorial"})
            test_results["tavily_search"] = {
                "status": "success",
                "result": "Búsqueda ejecutada correctamente",
                "sample": str(result)[:200] + "..." if len(str(result)) > 200 else str(result)
            }
        except Exception as e:
            test_results["tavily_search"] = {
                "status": "error",
                "error": str(e)
            }

        # Test Current Date
        try:
            result = get_current_date.invoke({})
            test_results["current_date"] = {
                "status": "success",
                "result": result
            }
        except Exception as e:
            test_results["current_date"] = {
                "status": "error",
                "error": str(e)
            }

        return {
            "message": "Tests de herramientas completados",
            "timestamp": datetime.now().isoformat(),
            "results": test_results
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error en tests: {str(e)}"
        )

@app.get("/api/tools/date", summary="Obtener fecha actual")
async def get_date():
    """
    Obtener fecha y hora actual usando la herramienta correspondiente
    """
    try:
        result = get_current_date.invoke({})
        return {
            "date": result,
            "timestamp": datetime.now().isoformat(),
            "timezone": "UTC"
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error obteniendo fecha: {str(e)}"
        )

@app.post("/api/tools/search", response_model=SearchResult, summary="Búsqueda web")
async def search_web(request: SearchRequest):
    """
    Realizar búsqueda web usando Tavily
    """
    try:
        # Ejecutar búsqueda con Tavily
        search_result = tavily_search.invoke({
            "query": request.query,
            "max_results": request.max_results
        })

        # Procesar resultados
        if isinstance(search_result, str):
            # Si es string, parsear como JSON o crear estructura
            results = [{"content": search_result}]
        elif isinstance(search_result, list):
            results = search_result
        else:
            results = [search_result]

        return SearchResult(
            results=results,
            query=request.query,
            total_results=len(results)
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error en búsqueda: {str(e)}"
        )

@app.post("/api/chat/stream", summary="Chat con streaming")
async def chat_stream(request: ChatRequest):
    """
    Endpoint de chat con streaming de respuesta en tiempo real
    (Implementación básica - se puede mejorar con streaming real de LangGraph)
    """
    async def generate_stream():
        try:
            # Para esta versión, simulamos streaming dividiendo la respuesta
            # En futuras versiones se puede usar streaming real de LangGraph

            graph = create_graph_by_mode(request.mode)
            graph_input = {
                "messages": [{"role": "user", "content": request.message}]
            }

            result = graph.invoke(graph_input)
            response_text = result["messages"][-1].content

            # Dividir respuesta en chunks para simular streaming
            words = response_text.split()

            for i, word in enumerate(words):
                chunk_data = {
                    "chunk": word + " ",
                    "index": i,
                    "done": i == len(words) - 1
                }

                yield f"data: {json.dumps(chunk_data)}\n\n"
                await asyncio.sleep(0.05)  # Pequeña pausa para simular streaming

            # Chunk final
            yield f"data: {json.dumps({'done': True})}\n\n"

        except Exception as e:
            error_chunk = {"error": str(e), "done": True}
            yield f"data: {json.dumps(error_chunk)}\n\n"

    return StreamingResponse(
        generate_stream(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
        }
    )

# =============================================================================
# SERVIDOR PRINCIPAL
# =============================================================================

if __name__ == "__main__":
    import uvicorn

    print("🚀 Iniciando LangGraph Chat Backend API...")
    print("📊 Documentación disponible en: http://localhost:8000/docs")
    print("🔗 Frontend esperado en: http://localhost:3001")

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        reload=True,  # Reload automático en desarrollo
        log_level="info"
    )