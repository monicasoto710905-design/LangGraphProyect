"""
Nodo de enrutamiento condicional para el grafo LangGraph.
Determina si se deben ejecutar herramientas o finalizar la conversación.
"""

from typing import Literal
from langchain_core.messages import AIMessage
from state import State
from utils.safe_output import safe_print, clean_text_for_windows


def route_tools(state: State) -> Literal["tools", "__end__"]:
    """
    Función de enrutamiento que determina el siguiente paso en el grafo.

    Examina el último mensaje del AI para determinar si:
    - Contiene tool_calls → ir a "tools"
    - No contiene tool_calls → ir a "__end__"

    Args:
        state: Estado actual del grafo

    Returns:
        "tools" si hay herramientas para ejecutar, "__end__" en caso contrario
    """
    messages = state["messages"]

    if not messages:
        return "__end__"

    # Obtener el último mensaje
    last_message = messages[-1]

    # Verificar si es un mensaje de AI con tool_calls
    if isinstance(last_message, AIMessage) and hasattr(last_message, 'tool_calls'):
        # Verificar si hay tool_calls y no están vacías
        if last_message.tool_calls and len(last_message.tool_calls) > 0:
            safe_print(f"🔀 Enrutamiento: Detectados {len(last_message.tool_calls)} tool_calls → dirigiendo a 'tools'")
            return "tools"

    safe_print("🔀 Enrutamiento: No hay tool_calls → dirigiendo a '__end__'")
    return "__end__"


def should_continue(state: State) -> Literal["continue", "__end__"]:
    """
    Función alternativa de enrutamiento para flujos más complejos.

    Determina si la conversación debe continuar o terminar basándose en:
    - Presencia de tool_calls en el último mensaje AI
    - Estado actual de la conversación

    Args:
        state: Estado actual del grafo

    Returns:
        "continue" si debe continuar el flujo, "__end__" si debe terminar
    """
    messages = state["messages"]

    if not messages:
        return "__end__"

    last_message = messages[-1]

    # Si el último mensaje es de una herramienta, continuar al chatbot
    if hasattr(last_message, 'type') and last_message.type == 'tool':
        safe_print("🔀 Enrutamiento: Mensaje de herramienta detectado → continuar")
        return "continue"

    # Si es un AI message con tool_calls, continuar
    if isinstance(last_message, AIMessage) and hasattr(last_message, 'tool_calls'):
        if last_message.tool_calls and len(last_message.tool_calls) > 0:
            safe_print("🔀 Enrutamiento: AI con tool_calls → continuar")
            return "continue"

    # En cualquier otro caso, terminar
    safe_print("🔀 Enrutamiento: Flujo completo → terminar")
    return "__end__"


class ConditionalRouter:
    """
    Clase para manejar enrutamiento condicional avanzado.
    Proporciona múltiples estrategias de enrutamiento según el contexto.
    """

    def __init__(self):
        self.routing_stats = {
            "total_routes": 0,
            "tools_routes": 0,
            "end_routes": 0,
            "continue_routes": 0
        }

    def route_with_stats(self, state: State) -> Literal["tools", "__end__"]:
        """
        Versión de route_tools que mantiene estadísticas de enrutamiento.

        Args:
            state: Estado actual del grafo

        Returns:
            Destino del enrutamiento
        """
        self.routing_stats["total_routes"] += 1

        destination = route_tools(state)

        if destination == "tools":
            self.routing_stats["tools_routes"] += 1
        else:
            self.routing_stats["end_routes"] += 1

        return destination

    def advanced_routing(self, state: State) -> Literal["tools", "chatbot", "__end__"]:
        """
        Enrutamiento avanzado que puede dirigir a múltiples destinos.

        Args:
            state: Estado actual del grafo

        Returns:
            Destino del enrutamiento (tools, chatbot, o __end__)
        """
        self.routing_stats["total_routes"] += 1

        messages = state["messages"]

        if not messages:
            self.routing_stats["end_routes"] += 1
            return "__end__"

        last_message = messages[-1]

        # Si el último mensaje es de una herramienta, volver al chatbot
        if hasattr(last_message, 'type') and last_message.type == 'tool':
            safe_print("🔀 Enrutamiento avanzado: Resultado de herramienta → volver a 'chatbot'")
            return "chatbot"

        # Si es AI con tool_calls, ir a herramientas
        if isinstance(last_message, AIMessage) and hasattr(last_message, 'tool_calls'):
            if last_message.tool_calls and len(last_message.tool_calls) > 0:
                safe_print("🔀 Enrutamiento avanzado: AI con tool_calls → ir a 'tools'")
                self.routing_stats["tools_routes"] += 1
                return "tools"

        # En cualquier otro caso, terminar
        safe_print("🔀 Enrutamiento avanzado: Conversación completa → '__end__'")
        self.routing_stats["end_routes"] += 1
        return "__end__"

    def get_routing_stats(self):
        """Retorna las estadísticas de enrutamiento."""
        return self.routing_stats.copy()

    def reset_stats(self):
        """Reinicia las estadísticas de enrutamiento."""
        self.routing_stats = {
            "total_routes": 0,
            "tools_routes": 0,
            "end_routes": 0,
            "continue_routes": 0
        }


def debug_routing(state: State) -> str:
    """
    Función de utilidad para debug del enrutamiento.

    Args:
        state: Estado actual del grafo

    Returns:
        String con información de debug sobre el enrutamiento
    """
    messages = state["messages"]

    if not messages:
        return clean_text_for_windows("🐛 Debug: No hay mensajes en el estado")

    last_message = messages[-1]
    debug_info = [
        clean_text_for_windows("🐛 Debug de Enrutamiento:"),
        f"   • Total de mensajes: {len(messages)}",
        f"   • Tipo del último mensaje: {type(last_message).__name__}",
        f"   • Contenido: {getattr(last_message, 'content', 'Sin contenido')[:100]}..."
    ]

    # Verificar tool_calls
    if isinstance(last_message, AIMessage) and hasattr(last_message, 'tool_calls'):
        tool_calls = last_message.tool_calls
        debug_info.append(f"   • Tool calls: {len(tool_calls) if tool_calls else 0}")
        if tool_calls:
            for i, tool_call in enumerate(tool_calls[:3]):  # Mostrar solo los primeros 3
                debug_info.append(f"     - Tool {i+1}: {tool_call.get('name', 'unknown')}")

    # Determinar enrutamiento
    route_destination = route_tools(state)
    debug_info.append(f"   • Destino: {route_destination}")

    return clean_text_for_windows("\n".join(debug_info))


# Instancia global del router para mantener estadísticas
conditional_router = ConditionalRouter()