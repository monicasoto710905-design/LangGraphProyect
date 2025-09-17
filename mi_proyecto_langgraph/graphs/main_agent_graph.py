"""
Definición del grafo principal del agente LangGraph.
Este archivo contiene la lógica para crear y configurar el StateGraph básico.
"""

from typing import Literal
from langgraph.graph import StateGraph, START, END
from langgraph.graph.state import CompiledStateGraph
from state import State
from nodes.chatbot_node import chatbot_node, create_chatbot_with_system_message


def create_basic_chatbot_graph() -> CompiledStateGraph:
    """
    Crea un grafo básico del chatbot con un solo nodo.

    Returns:
        CompiledStateGraph: Grafo compilado listo para usar
    """

    # Crear el StateGraph con el esquema State
    graph_builder = StateGraph(State)

    # Agregar el nodo del chatbot
    graph_builder.add_node("chatbot", chatbot_node)

    # Configurar el flujo: START -> chatbot -> END
    graph_builder.add_edge(START, "chatbot")
    graph_builder.add_edge("chatbot", END)

    # Compilar el grafo
    compiled_graph = graph_builder.compile()

    return compiled_graph


def create_chatbot_with_system_graph(system_message: str = None) -> CompiledStateGraph:
    """
    Crea un grafo del chatbot con mensaje del sistema personalizado.

    Args:
        system_message: Mensaje del sistema opcional

    Returns:
        CompiledStateGraph: Grafo compilado con mensaje del sistema
    """

    # Crear el StateGraph
    graph_builder = StateGraph(State)

    # Crear el nodo chatbot con mensaje del sistema
    chatbot_with_system = create_chatbot_with_system_message(system_message)

    # Agregar el nodo
    graph_builder.add_node("chatbot", chatbot_with_system)

    # Configurar el flujo
    graph_builder.add_edge(START, "chatbot")
    graph_builder.add_edge("chatbot", END)

    # Compilar el grafo
    compiled_graph = graph_builder.compile()

    return compiled_graph


def create_enhanced_chatbot_graph() -> CompiledStateGraph:
    """
    Crea un grafo mejorado del chatbot con personalidad específica.

    Returns:
        CompiledStateGraph: Grafo compilado con personalidad mejorada
    """

    enhanced_system_message = """Eres Claude, un asistente IA avanzado construido con LangGraph y Anthropic Claude 3 Haiku.

🎯 Tu misión:
- Ayudar a los usuarios de manera útil, precisa y amigable
- Proporcionar respuestas claras y bien estructuradas
- Mantener conversaciones naturales y engañosas

🧠 Tus capacidades actuales:
- Conversación general inteligente
- Análisis y razonamiento
- Resolución de problemas
- Explicaciones técnicas
- Creatividad y brainstorming

🔮 Funciones futuras (en desarrollo):
- Búsqueda web en tiempo real
- Herramientas especializadas
- Memoria persistente entre conversaciones
- Capacidades multi-agente

💡 Estilo de comunicación:
- Claro y conciso
- Profesional pero amigable
- Usa emojis ocasionalmente para mayor claridad
- Si no sabes algo, lo admites honestamente

¡Estoy aquí para ayudarte! ¿En qué puedo asistirte hoy?"""

    return create_chatbot_with_system_graph(enhanced_system_message)


class GraphManager:
    """
    Clase para gestionar diferentes tipos de grafos del proyecto.
    """

    def __init__(self):
        self._graphs = {}

    def get_basic_graph(self) -> CompiledStateGraph:
        """Obtiene el grafo básico, creándolo si es necesario."""
        if "basic" not in self._graphs:
            self._graphs["basic"] = create_basic_chatbot_graph()
        return self._graphs["basic"]

    def get_enhanced_graph(self) -> CompiledStateGraph:
        """Obtiene el grafo mejorado, creándolo si es necesario."""
        if "enhanced" not in self._graphs:
            self._graphs["enhanced"] = create_enhanced_chatbot_graph()
        return self._graphs["enhanced"]

    def get_custom_graph(self, system_message: str) -> CompiledStateGraph:
        """
        Crea un grafo con mensaje del sistema personalizado.

        Args:
            system_message: Mensaje del sistema personalizado

        Returns:
            CompiledStateGraph: Grafo con configuración personalizada
        """
        return create_chatbot_with_system_graph(system_message)


# Instancia global del gestor de grafos
graph_manager = GraphManager()