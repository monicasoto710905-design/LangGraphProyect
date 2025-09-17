# 🤖 LangGraph Chat Backend

Backend Python con FastAPI para el proyecto LangGraph con Claude 3 Haiku. Incluye herramientas de búsqueda web Tavily y arquitectura de grafos LangGraph.

## 📋 Información del Proyecto

- **Proyecto**: LangGraph Chat Backend
- **Autor**: Salvador Cordova
- **Versión**: 0.3.0 (Fase 3 completada + Fase 4 pendiente)
- **Framework**: FastAPI + LangGraph + Python
- **Estado**: ✅ CLI funcional | ⏳ API REST pendiente

## 🏗️ Arquitectura del Sistema

```
┌─────────────────────────────────────────────────────────────┐
│                   FRONTEND (Next.js)                       │
│                 http://localhost:3001                      │
│                        ✅ Listo                            │
└─────────────────────────┬───────────────────────────────────┘
                          │ HTTP/REST API
                          │ (Pendiente implementación)
┌─────────────────────────▼───────────────────────────────────┐
│               BACKEND (FastAPI + Python)                   │
│                 http://localhost:8000                      │
│                      ⏳ Por crear                          │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────────┐  ┌─────────────────┐  ┌──────────────┐ │
│  │   FastAPI       │  │   LangGraph     │  │  Herramientas│ │
│  │   Server        │  │    Grafos       │  │    Tavily    │ │
│  │  (Pendiente)    │  │  ✅ Funcional   │  │ ✅ Funcional │ │
│  └─────────────────┘  └─────────────────┘  └──────────────┘ │
│           │                     │                     │     │
│           └─────────────────────┼─────────────────────┘     │
│                                 │                           │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │                Estado Actual (CLI)                     │ │
│  │  • 4 modos de chat funcionando ✅                     │ │
│  │  • Herramientas Tavily integradas ✅                  │ │
│  │  • Claude 3 Haiku configurado ✅                      │ │
│  │  • Enrutamiento condicional ✅                        │ │
│  └─────────────────────────────────────────────────────────┘ │
│                                 │                           │
└─────────────────────────────────┼───────────────────────────┘
                                  │
┌─────────────────────────────────▼───────────────────────────┐
│                    APIs EXTERNAS                           │
│  ┌────────────────┐  ┌────────────────┐  ┌───────────────┐ │
│  │  Anthropic     │  │     Tavily     │  │   Variables   │ │
│  │ Claude 3 Haiku │  │  Search API    │  │   Entorno     │ │
│  │   ✅ Activo    │  │  ✅ Activo     │  │  ✅ Config    │ │
│  └────────────────┘  └────────────────┘  └───────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

## 🚀 Estado Actual (Fase 3 Completada)

### ✅ **Funcionalidades Implementadas**
- **CLI Interactivo**: Menu con 9 opciones funcionales
- **4 Modos de Chat**: Básico, Mejorado, Web, Avanzado
- **Grafos LangGraph**: 2 grafos principales implementados
- **Herramientas Tavily**: Búsqueda web y noticias en tiempo real
- **Claude 3 Haiku**: Integración completa y optimizada
- **Enrutamiento Inteligente**: Condicional basado en tool_calls
- **Sistema de Testing**: Pruebas de componentes individuales

### ⏳ **Pendiente (Fase 4A - API REST)**
- **Servidor FastAPI**: Wrapper HTTP para grafos existentes
- **Endpoints REST**: Exposición de funcionalidades vía HTTP
- **Modelos Pydantic**: Validación de requests/responses
- **CORS Configuration**: Para conectar con frontend
- **Error Handling**: Manejo HTTP de errores
- **Documentation**: OpenAPI/Swagger automática

## 🛠️ Stack Tecnológico Actual

| Tecnología | Versión | Estado | Propósito |
|------------|---------|--------|-----------|
| **Python** | 3.11+ | ✅ | Lenguaje principal |
| **LangGraph** | 0.2.0+ | ✅ | Framework de grafos |
| **LangChain** | 3.0+ | ✅ | Integración LLM |
| **Claude 3 Haiku** | Latest | ✅ | Modelo LLM |
| **Tavily API** | Latest | ✅ | Búsqueda web |
| **FastAPI** | - | ⏳ | Servidor HTTP |
| **Pydantic** | - | ⏳ | Validación datos |
| **Uvicorn** | - | ⏳ | Servidor ASGI |

## 📂 Estructura del Proyecto Actual

```
mi_proyecto_langgraph/
├── 📄 main.py                          # ✅ CLI principal (9 opciones)
├── 📄 config.py                        # ✅ Configuración central
├── 📄 state.py                         # ✅ Esquemas de estado
├── 📄 requirements.txt                  # ✅ Dependencias Python
├── 📄 .env                             # ✅ Variables de entorno
├── 📁 nodes/                           # ✅ Nodos de grafo
│   ├── 📄 chatbot_node.py              # ✅ Lógica LLM
│   ├── 📄 tool_execution_node.py       # ✅ Ejecución herramientas
│   └── 📄 routing_node.py              # ✅ Enrutamiento condicional
├── 📁 tools/                           # ✅ Herramientas externas
│   └── 📄 search_tool.py               # ✅ Tavily search + fecha
├── 📁 graphs/                          # ✅ Definiciones de grafo
│   ├── 📄 main_agent_graph.py          # ✅ Grafo básico
│   └── 📄 agent_with_tools_graph.py    # ✅ Grafo con herramientas
├── 📁 utils/                           # ✅ Utilidades
│   └── 📄 visualization.py             # ✅ Visualización Mermaid
├── 📁 tests/                           # ✅ Testing
│   ├── 📄 test_basic.py                # ✅ Pruebas básicas
│   └── 📄 test_tools.py                # ✅ Pruebas herramientas
├── 📁 memory/                          # 🔄 Preparado para Fase 5
└── 📄 README.md                        # 📄 Este archivo
```

## 🔌 API REST - Implementación Planificada (Fase 4A)

### 🎯 **Nuevo Archivo: `main_api.py` (Por crear)**

```python
# Estructura planificada del servidor FastAPI

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
import time

# Importar grafos existentes
from graphs.agent_with_tools_graph import create_advanced_agent_graph
from graphs.main_agent_graph import create_basic_graph
from tools.search_tool import get_available_tools
from config import config

app = FastAPI(
    title="LangGraph Chat API",
    description="Backend API para LangGraph Chat con Claude 3 Haiku",
    version="0.4.0"
)

# CORS para frontend Next.js
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

# Modelos Pydantic para requests/responses
class ChatRequest(BaseModel):
    message: str
    thread_id: Optional[str] = None
    mode: Optional[str] = "advanced"

class ChatResponse(BaseModel):
    response: str
    thread_id: Optional[str] = None
    tool_calls: Optional[List[dict]] = []
    metadata: Optional[dict] = {}

# Endpoints implementados...
```

### 📡 **Endpoints API REST Planificados**

| Método | Endpoint | Descripción | Estado | Implementación |
|--------|----------|-------------|--------|----------------|
| **GET** | `/` | **Raíz de la API** | ⏳ | Información básica |
| **GET** | `/health` | **Health check** | ⏳ | Estado del servidor |
| **POST** | `/api/chat` | **💬 Chat principal** | ⏳ | Grafos existentes |
| **GET** | `/api/status` | **📊 Estado backend** | ⏳ | Info del sistema |
| **GET** | `/api/tools/test` | **🔧 Test herramientas** | ⏳ | Validar Tavily |
| **GET** | `/api/tools/date` | **📅 Fecha actual** | ⏳ | Herramienta fecha |
| **POST** | `/api/tools/search` | **🔍 Búsqueda web** | ⏳ | Herramienta Tavily |
| **GET** | `/api/graphs/info` | **📈 Info grafos** | ⏳ | Estadísticas |
| **GET** | `/docs` | **📚 Documentación** | ⏳ | Swagger UI automático |

### 📝 **Modelos de Datos API (Pydantic)**

#### 📤 **Input Models (Requests)**

```python
# ChatRequest - Mensaje de chat
class ChatRequest(BaseModel):
    message: str                    # Mensaje del usuario
    thread_id: Optional[str] = None # ID de hilo (para memoria)
    mode: Literal["basic", "enhanced", "web", "advanced"] = "advanced"

# SearchRequest - Búsqueda web
class SearchRequest(BaseModel):
    query: str                      # Consulta de búsqueda
    max_results: Optional[int] = 3  # Máximo resultados

# ToolTestRequest - Test de herramientas
class ToolTestRequest(BaseModel):
    tool_name: Optional[str] = None # Herramienta específica
```

#### 📥 **Output Models (Responses)**

```python
# ChatResponse - Respuesta de chat
class ChatResponse(BaseModel):
    response: str                   # Respuesta del bot
    thread_id: Optional[str] = None # ID de hilo
    tool_calls: List[ToolCall] = [] # Herramientas usadas
    metadata: ChatMetadata

# ToolCall - Llamada a herramienta
class ToolCall(BaseModel):
    id: str                         # ID único
    name: str                       # Nombre herramienta
    args: Dict[str, Any]            # Argumentos
    result: Optional[str] = None    # Resultado

# BackendStatus - Estado del backend
class BackendStatus(BaseModel):
    status: Literal["healthy", "error"]  # Estado general
    tools: List[ToolStatus]             # Estado herramientas
    model: str = "claude-3-haiku"       # Modelo LLM
    version: str = "0.4.0"              # Versión API
    uptime: float                       # Tiempo funcionando

# ToolStatus - Estado de herramienta
class ToolStatus(BaseModel):
    name: str                       # Nombre
    available: bool                 # Disponible
    status: str                     # Descripción estado
    last_test: Optional[str] = None # Última prueba

# ChatMetadata - Metadatos de respuesta
class ChatMetadata(BaseModel):
    model: str = "claude-3-haiku"   # Modelo usado
    tools_used: List[str] = []      # Herramientas usadas
    processing_time: float          # Tiempo procesamiento
    graph_used: str                 # Grafo usado
```

### 🎨 **Implementación de Endpoints (Planificada)**

#### 1️⃣ **POST /api/chat** - Chat Principal

```python
@app.post("/api/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """
    Endpoint principal de chat que usa los grafos LangGraph existentes.

    Modes:
    - basic: Grafo básico sin herramientas
    - enhanced: Grafo básico con personalidad
    - web: Grafo con herramientas Tavily
    - advanced: Grafo completo con personalidad + herramientas
    """
    start_time = time.time()

    try:
        # Seleccionar grafo basado en modo
        if request.mode in ["web", "advanced"]:
            graph = create_advanced_agent_graph()
        else:
            graph = create_basic_graph()

        # Preparar input para grafo
        graph_input = {
            "messages": [{"role": "user", "content": request.message}]
        }

        # Ejecutar grafo (código existente)
        result = graph.invoke(graph_input)

        # Procesar respuesta
        response_message = result["messages"][-1]

        # Extraer tool_calls si existen
        tool_calls = []
        if hasattr(response_message, 'tool_calls'):
            tool_calls = [
                ToolCall(
                    id=tc.get("id", ""),
                    name=tc.get("name", ""),
                    args=tc.get("args", {}),
                    result=tc.get("result")
                ) for tc in response_message.tool_calls
            ]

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
        raise HTTPException(status_code=500, detail=str(e))
```

#### 2️⃣ **GET /api/status** - Estado del Backend

```python
@app.get("/api/status", response_model=BackendStatus)
async def get_backend_status():
    """Estado completo del backend y herramientas."""

    # Usar función existente de config
    tools_status = config.validate_tools_status()

    tool_statuses = [
        ToolStatus(
            name=name,
            available=status.startswith("✅"),
            status=status,
            last_test=datetime.now().isoformat()
        )
        for name, status in tools_status.items()
    ]

    return BackendStatus(
        status="healthy" if all(t.available for t in tool_statuses) else "error",
        tools=tool_statuses,
        model="claude-3-haiku",
        version="0.4.0",
        uptime=time.time() - start_time  # Tiempo desde inicio
    )
```

#### 3️⃣ **Otros Endpoints**

```python
# Herramientas individuales
@app.get("/api/tools/date")
async def get_current_date():
    """Obtener fecha actual usando herramienta existente."""
    from tools.search_tool import get_current_date
    result = get_current_date.invoke({})
    return {"date": result}

@app.post("/api/tools/search")
async def search_web(request: SearchRequest):
    """Búsqueda web usando Tavily."""
    from tools.search_tool import web_search
    result = web_search.invoke({
        "query": request.query,
        "max_results": request.max_results
    })
    return {"results": result}

# Info del sistema
@app.get("/api/graphs/info")
async def get_graphs_info():
    """Información sobre grafos disponibles."""
    return {
        "available_graphs": ["basic", "enhanced", "web", "advanced"],
        "current_tools": len(get_available_tools()),
        "llm_model": "claude-3-haiku"
    }
```

## 🚦 Estado de Integración

### ✅ **Backend Actual (CLI)**
- **Grafos LangGraph**: ✅ 2 grafos funcionales
- **Herramientas**: ✅ Tavily + fecha funcionando
- **Claude 3 Haiku**: ✅ Integrado y optimizado
- **CLI Interface**: ✅ 9 opciones disponibles
- **Testing**: ✅ Pruebas básicas implementadas

### ⏳ **API REST (Pendiente - Fase 4A)**
- **FastAPI Server**: ⏳ Por implementar
- **Endpoints**: ⏳ 6 endpoints planificados
- **Pydantic Models**: ⏳ Por crear
- **CORS Config**: ⏳ Para frontend
- **Error Handling**: ⏳ Manejo HTTP

### 🔄 **Frontend Integration**
- **Frontend Ready**: ✅ Esperando en http://localhost:3001
- **API Client**: ✅ Implementado y listo
- **Error Handling**: ✅ Manejo robusto

## 📦 Instalación y Configuración

### 1️⃣ **Entorno Actual (CLI)**

```bash
# Navegar al proyecto
cd mi_proyecto_langgraph

# Activar entorno virtual
.\venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Ejecutar CLI actual
python main.py
# ✅ Menu con 9 opciones funcionales
```

### 2️⃣ **Configuración API REST (Pendiente)**

```bash
# Instalar FastAPI y dependencias
pip install fastapi uvicorn python-multipart

# Actualizar requirements.txt
echo "fastapi==0.104.1" >> requirements.txt
echo "uvicorn==0.24.0" >> requirements.txt
echo "python-multipart==0.0.6" >> requirements.txt

# Iniciar servidor API (cuando esté implementado)
python main_api.py
# ⏳ Servidor en http://localhost:8000
```

### 3️⃣ **Variables de Entorno**

```bash
# .env (ya configurado)
ANTHROPIC_API_KEY=your-anthropic-key       # ✅ Configurado
TAVILY_API_KEY=your-tavily-key             # ✅ Configurado
ENVIRONMENT=development                     # ✅ Configurado
```

## 🧪 Testing del Sistema

### ✅ **Testing CLI Actual**

```bash
# Probar modo básico
python main.py → Opción 1

# Probar modo con herramientas web
python main.py → Opción 4

# Probar herramientas individuales
python main.py → Opción 6

# Ejecutar tests automatizados
python -m pytest tests/
```

### ⏳ **Testing API REST (Pendiente)**

```bash
# Cuando esté implementado:

# Test health check
curl http://localhost:8000/health

# Test chat endpoint
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hola", "mode": "advanced"}'

# Test status endpoint
curl http://localhost:8000/api/status

# Documentación automática
open http://localhost:8000/docs  # Swagger UI
```

## 🔗 Diagrama Completo de Arquitectura API

```mermaid
graph TB
    subgraph "🖥️ FRONTEND - Next.js (Puerto 3001)"
        subgraph "📱 UI Components"
            A1[page.tsx<br/>Selector de Modo]
            A2[ChatInterface.tsx<br/>Chat Principal]
            A3[MessageList<br/>Lista Mensajes]
            A4[MessageInput<br/>Input Usuario]
        end

        subgraph "🔗 Hooks & State"
            B1[useChat.ts<br/>Estado Chat]
            B2[Zustand Store<br/>Estado Global]
        end

        subgraph "🌐 API Layer"
            C1[client.ts<br/>API Client]
            C2[types/chat.ts<br/>TypeScript Types]
        end

        A1 --> A2
        A2 --> A3
        A2 --> A4
        A2 --> B1
        B1 --> C1
        C1 --> C2
    end

    subgraph "🔄 API REST HTTP/HTTPS"
        D1[GET /api/status<br/>📊 Estado Backend]
        D2[POST /api/chat<br/>💬 Enviar Mensaje]
        D3[POST /api/chat/stream<br/>🌊 Chat Streaming]
        D4[GET /api/tools/test<br/>🧪 Test Herramientas]
        D5[GET /api/tools/date<br/>📅 Fecha Actual]
        D6[POST /api/tools/search<br/>🔍 Búsqueda Web]
    end

    subgraph "⚙️ BACKEND - FastAPI + Python (Puerto 8000)"
        subgraph "🛣️ FastAPI Routes"
            E1[main_api.py<br/>Servidor Principal]
            E2[routes/chat.py<br/>Rutas Chat]
            E3[routes/tools.py<br/>Rutas Herramientas]
            E4[routes/status.py<br/>Rutas Estado]
        end

        subgraph "🧠 LangGraph Engine"
            F1[graph_manager.py<br/>Gestor Principal]
            F2[agent_with_tools_graph.py<br/>Grafo Agente]
            F3[nodes/<br/>Nodos Procesamiento]
            F4[state_schemas.py<br/>Esquemas Estado]
        end

        subgraph "🔧 Tools & Services"
            G1[tools/tavily_search.py<br/>Búsqueda Web]
            G2[tools/current_date.py<br/>Fecha Actual]
            G3[claude_client.py<br/>Cliente Claude]
            G4[config.py<br/>Configuración]
        end

        E1 --> E2
        E1 --> E3
        E1 --> E4
        E2 --> F1
        E3 --> F1
        F1 --> F2
        F2 --> F3
        F3 --> G1
        F3 --> G2
        F2 --> G3
    end

    subgraph "🌐 Servicios Externos"
        H1[🤖 Claude 3 Haiku<br/>Anthropic API]
        H2[🔍 Tavily Search<br/>API Búsqueda Web]
    end

    %% Conexiones Frontend -> API
    C1 -.->|HTTP Request| D1
    C1 -.->|HTTP Request| D2
    C1 -.->|HTTP Request| D3
    C1 -.->|HTTP Request| D4
    C1 -.->|HTTP Request| D5
    C1 -.->|HTTP Request| D6

    %% Conexiones API -> Backend
    D1 -.->|Route| E4
    D2 -.->|Route| E2
    D3 -.->|Route| E2
    D4 -.->|Route| E3
    D5 -.->|Route| E3
    D6 -.->|Route| E3

    %% Conexiones Backend -> Externos
    G3 -.->|API Call| H1
    G1 -.->|API Call| H2

    %% Estilos
    classDef frontend fill:#e1f5fe,stroke:#01579b,stroke-width:2px
    classDef api fill:#f3e5f5,stroke:#4a148c,stroke-width:2px
    classDef backend fill:#e8f5e8,stroke:#1b5e20,stroke-width:2px
    classDef external fill:#fff3e0,stroke:#e65100,stroke-width:2px

    class A1,A2,A3,A4,B1,B2,C1,C2 frontend
    class D1,D2,D3,D4,D5,D6 api
    class E1,E2,E3,E4,F1,F2,F3,F4,G1,G2,G3,G4 backend
    class H1,H2 external
```

## 📡 Flujo de Datos y Secuencias

```mermaid
sequenceDiagram
    participant U as 👤 Usuario
    participant FE as 🖥️ Frontend
    participant API as 🔗 API REST
    participant BE as ⚙️ Backend
    participant LG as 🧠 LangGraph
    participant C as 🤖 Claude
    participant T as 🔍 Tavily

    Note over U,T: 🚀 Flujo Completo de Chat

    U->>FE: Escribe mensaje
    FE->>FE: useChat.sendMessage()
    FE->>API: POST /api/chat<br/>{message, mode, thread_id}

    API->>BE: FastAPI endpoint
    BE->>LG: Procesar con grafo
    LG->>LG: Determinar herramientas
    LG->>C: Consultar Claude 3 Haiku
    C->>LG: Respuesta LLM

    alt Si necesita búsqueda web
        LG->>T: Búsqueda Tavily
        T->>LG: Resultados web
        LG->>C: Contexto + resultados
        C->>LG: Respuesta final
    end

    LG->>BE: Estado final
    BE->>API: ChatResponse
    API->>FE: JSON response
    FE->>FE: Actualizar UI
    FE->>U: Mostrar respuesta

    Note over U,T: 📊 Health Check

    FE->>API: GET /api/status
    API->>BE: Check health
    BE->>BE: Validar herramientas
    BE->>API: BackendStatus
    API->>FE: Estado sistema
    FE->>U: Indicador conexión
```

## 🔧 Arquitectura de Archivos y Conexiones

```mermaid
graph LR
    subgraph "📁 Frontend Structure"
        F1[src/app/page.tsx] --> F2[src/components/chat/ChatInterface.tsx]
        F2 --> F3[src/hooks/useChat.ts]
        F3 --> F4[src/lib/api/client.ts]
        F4 --> F5[src/types/chat.ts]
    end

    subgraph "📁 Backend Structure"
        B1[main_api.py] --> B2[routes/chat.py]
        B1 --> B3[routes/tools.py]
        B1 --> B4[routes/status.py]
        B2 --> B5[graph_manager.py]
        B3 --> B5
        B5 --> B6[graphs/agent_with_tools_graph.py]
        B6 --> B7[nodes/]
        B7 --> B8[tools/]
        B8 --> B9[config.py]
    end

    F4 -.->|HTTP/REST| B1
    B8 -.->|API| EXT1[Claude API]
    B8 -.->|API| EXT2[Tavily API]

    classDef frontend fill:#e1f5fe,stroke:#01579b
    classDef backend fill:#e8f5e8,stroke:#1b5e20
    classDef external fill:#fff3e0,stroke:#e65100

    class F1,F2,F3,F4,F5 frontend
    class B1,B2,B3,B4,B5,B6,B7,B8,B9 backend
    class EXT1,EXT2 external
```

## 🎯 Roadmap de Implementación

### 📍 **Fase Actual: 3 ✅ Completada**
- Chatbot básico con LangGraph
- Herramientas Tavily integradas
- Claude 3 Haiku funcionando
- CLI con 9 opciones
- Sistema de testing básico

### 📍 **Fase 4A: API REST ⏳ Siguiente**
1. **Crear `main_api.py`** con FastAPI
2. **Implementar endpoints** básicos
3. **Configurar CORS** para frontend
4. **Testing integración** frontend ↔ backend
5. **Documentación API** automática

### 📍 **Futuras Fases**
- **Fase 4B**: Sistema de memoria persistente
- **Fase 5**: Streaming en tiempo real
- **Fase 6**: Multi-agente y subgrafos
- **Fase 7**: Persistencia PostgreSQL
- **Fase 8**: Testing y documentación

## 🐛 Troubleshooting

### **CLI Actual (Funcional)**
- ✅ **Tests básicos**: `python -m pytest tests/`
- ✅ **Verificar herramientas**: Opción 6 en menu
- ✅ **Debug grafos**: Opción 5 en menu

### **API REST (Pendiente)**
- ⏳ **Puerto ocupado**: Configurar puerto alternativo
- ⏳ **CORS errors**: Verificar configuración CORS
- ⏳ **Timeout**: Ajustar timeouts FastAPI

## 📊 Métricas del Proyecto

| Métrica | Valor Actual | Estado |
|---------|--------------|--------|
| **Líneas de código** | ~2,800 | ✅ |
| **Archivos Python** | 14 | ✅ |
| **Herramientas** | 3 (Tavily, fecha, noticias) | ✅ |
| **Grafos LangGraph** | 2 (básico, avanzado) | ✅ |
| **Cobertura tests** | ~85% | ✅ |
| **Endpoints API** | 0/6 | ⏳ |

## 📄 Licencia

Proyecto personal - MIT License

---

**🚀 Backend sólido con CLI funcional, listo para expansión a API REST!**