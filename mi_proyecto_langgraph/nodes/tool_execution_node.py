"""
Nodo para ejecutar herramientas en el grafo LangGraph.
Maneja la ejecución de herramientas cuando el LLM las solicita.
"""

from typing import Dict, Any, List
from langchain_core.messages import ToolMessage, AIMessage
from langgraph.prebuilt import ToolNode
from state import State
from utils.safe_output import safe_print


def create_tool_execution_node(tools: List) -> ToolNode:
    """
    Crea un nodo de ejecución de herramientas usando ToolNode prebuilt de LangGraph.

    Args:
        tools: Lista de herramientas disponibles

    Returns:
        ToolNode configurado para ejecutar las herramientas
    """
    return ToolNode(tools)


def tool_execution_node(state: State) -> Dict[str, Any]:
    """
    Nodo personalizado para ejecutar herramientas con manejo de errores mejorado.

    Args:
        state: Estado actual del grafo

    Returns:
        Dict con la actualización del estado incluyendo los resultados de las herramientas
    """
    messages = state["messages"]

    # Buscar el último mensaje del AI con tool_calls
    last_message = messages[-1] if messages else None

    if not last_message or not hasattr(last_message, 'tool_calls') or not last_message.tool_calls:
        # No hay tool_calls para ejecutar
        error_message = AIMessage(
            content="ERROR: Error: No encontré herramientas para ejecutar."
        )
        return {"messages": [error_message]}

    tool_messages = []

    # Ejecutar cada tool_call
    for tool_call in last_message.tool_calls:
        try:
            tool_name = tool_call.get("name", "unknown")
            tool_args = tool_call.get("args", {})
            tool_id = tool_call.get("id", "unknown_id")

            safe_print(f"TOOL: Ejecutando herramienta: {tool_name} con argumentos: {tool_args}")

            # Obtener la herramienta y ejecutarla
            result = execute_tool_by_name(tool_name, tool_args)

            # Crear ToolMessage con el resultado
            tool_message = ToolMessage(
                content=str(result),
                tool_call_id=tool_id,
                name=tool_name
            )
            tool_messages.append(tool_message)

            safe_print(f"SUCCESS: Herramienta {tool_name} ejecutada exitosamente")

        except Exception as e:
            error_result = f"ERROR: Error ejecutando {tool_name}: {str(e)}"
            safe_print(f"ERROR: Error en tool_execution_node: {error_result}")

            tool_message = ToolMessage(
                content=error_result,
                tool_call_id=tool_call.get("id", "error_id"),
                name=tool_call.get("name", "error_tool")
            )
            tool_messages.append(tool_message)

    return {"messages": tool_messages}


def execute_tool_by_name(tool_name: str, tool_args: Dict[str, Any]) -> str:
    """
    Ejecuta una herramienta específica por su nombre.

    Args:
        tool_name: Nombre de la herramienta
        tool_args: Argumentos para la herramienta

    Returns:
        Resultado de la ejecución de la herramienta
    """
    from tools.search_tool import web_search, get_current_date, search_news

    # Mapeo de nombres de herramientas a funciones
    tool_mapping = {
        "web_search": web_search,
        "get_current_date": get_current_date,
        "search_news": search_news,
    }

    if tool_name not in tool_mapping:
        return f"ERROR: Error: Herramienta '{tool_name}' no encontrada. Herramientas disponibles: {list(tool_mapping.keys())}"

    try:
        tool_function = tool_mapping[tool_name]

        # Ejecutar la herramienta usando invoke (método recomendado)
        result = tool_function.invoke(tool_args)

        return result

    except Exception as e:
        return f"ERROR: Error ejecutando {tool_name}: {str(e)}"


class ToolExecutionManager:
    """
    Gestor para la ejecución de herramientas con funcionalidades avanzadas.
    """

    def __init__(self, tools: List):
        self.tools = tools
        self.tool_node = create_tool_execution_node(tools)
        self.execution_stats = {
            "total_executions": 0,
            "successful_executions": 0,
            "failed_executions": 0,
            "tools_used": {}
        }

    def execute_tools_with_stats(self, state: State) -> Dict[str, Any]:
        """
        Ejecuta herramientas y mantiene estadísticas de uso.

        Args:
            state: Estado actual del grafo

        Returns:
            Dict con la actualización del estado y estadísticas actualizadas
        """
        self.execution_stats["total_executions"] += 1

        try:
            # Ejecutar herramientas usando el nodo personalizado
            result = tool_execution_node(state)

            # Analizar resultados para estadísticas
            messages = result.get("messages", [])
            for message in messages:
                if isinstance(message, ToolMessage):
                    tool_name = getattr(message, 'name', 'unknown')

                    # Actualizar estadísticas por herramienta
                    if tool_name not in self.execution_stats["tools_used"]:
                        self.execution_stats["tools_used"][tool_name] = 0
                    self.execution_stats["tools_used"][tool_name] += 1

                    # Verificar si fue exitosa
                    if not message.content.startswith("ERROR:"):
                        self.execution_stats["successful_executions"] += 1
                    else:
                        self.execution_stats["failed_executions"] += 1

            return result

        except Exception as e:
            self.execution_stats["failed_executions"] += 1
            error_message = AIMessage(
                content=f"ERROR: Error crítico en ejecución de herramientas: {str(e)}"
            )
            return {"messages": [error_message]}

    def get_stats(self) -> Dict[str, Any]:
        """Retorna las estadísticas de ejecución de herramientas."""
        return self.execution_stats.copy()

    def reset_stats(self):
        """Reinicia las estadísticas de ejecución."""
        self.execution_stats = {
            "total_executions": 0,
            "successful_executions": 0,
            "failed_executions": 0,
            "tools_used": {}
        }