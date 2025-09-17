"""
Grafo del agente LangGraph con herramientas integradas.
Implementa el flujo: chatbot → routing → tools → chatbot → end
"""

from typing import List
from langgraph.graph import StateGraph, START, END
from langgraph.graph.state import CompiledStateGraph
from langchain_core.tools import BaseTool

from state import State
from config import config
from nodes.chatbot_node import chatbot_node
from nodes.tool_execution_node import tool_execution_node, create_tool_execution_node
from nodes.routing_node import route_tools
from tools.search_tool import get_available_tools


def create_agent_with_tools_graph(tools: List[BaseTool] = None) -> CompiledStateGraph:
    """
    Crea un grafo de agente con herramientas usando el patrón oficial de LangGraph.

    Este grafo implementa el flujo:
    START → chatbot → routing → [tools → chatbot] → END

    Args:
        tools: Lista de herramientas a integrar. Si es None, usa herramientas por defecto.

    Returns:
        CompiledStateGraph: Grafo compilado con herramientas
    """
    # Usar herramientas por defecto si no se proporcionan
    if tools is None:
        tools = get_available_tools()

    # Crear LLM con herramientas vinculadas
    llm_with_tools = config.get_llm_with_tools(tools)

    def chatbot_with_tools(state: State) -> dict:
        """Nodo chatbot que usa LLM con herramientas vinculadas."""
        messages = state["messages"]

        try:
            # Invocar LLM con herramientas
            response = llm_with_tools.invoke(messages)
            return {"messages": [response]}

        except Exception as e:
            from langchain_core.messages import AIMessage
            error_message = AIMessage(
                content=f"ERROR: Error en chatbot con herramientas: {str(e)}"
            )
            return {"messages": [error_message]}

    # Crear el StateGraph
    graph_builder = StateGraph(State)

    # Agregar nodos
    graph_builder.add_node("chatbot", chatbot_with_tools)
    graph_builder.add_node("tools", tool_execution_node)

    # Configurar flujo
    graph_builder.add_edge(START, "chatbot")

    # Arista condicional: chatbot → [tools o END]
    graph_builder.add_conditional_edges(
        "chatbot",
        route_tools,
        {
            "tools": "tools",
            "__end__": END,
        }
    )

    # Arista: tools → chatbot (para continuar el ciclo)
    graph_builder.add_edge("tools", "chatbot")

    # Compilar el grafo
    compiled_graph = graph_builder.compile()

    return compiled_graph


def create_advanced_agent_graph(tools: List[BaseTool] = None, system_message: str = None) -> CompiledStateGraph:
    """
    Crea un grafo de agente avanzado con personalidad y herramientas.

    Args:
        tools: Lista de herramientas a integrar
        system_message: Mensaje del sistema personalizado

    Returns:
        CompiledStateGraph: Grafo compilado avanzado
    """
    if tools is None:
        tools = get_available_tools()

    if system_message is None:
        system_message = """Eres Claude, un asistente IA avanzado con acceso a herramientas de búsqueda web en tiempo real.

Tu misión es ayudar a los usuarios con información precisa y actualizada. Tienes acceso a las siguientes herramientas:

- web_search: Para búsqueda general en internet
- search_news: Para noticias recientes sobre temas específicos
- get_current_date: Para obtener la fecha y hora actual exacta

Usa estas herramientas cuando necesites:
- Fechas, eventos actuales, noticias recientes
- Información que cambia frecuentemente
- Datos específicos que no conoces
- Verificar información cuando tengas dudas

Responde de manera clara y directa. Cuando uses información obtenida de las herramientas, procesa los resultados y presenta la información de forma útil al usuario. Si una herramienta proporciona información, úsala en tu respuesta final."""

    # Crear LLM con herramientas vinculadas
    llm_with_tools = config.get_llm_with_tools(tools)

    def advanced_chatbot(state: State) -> dict:
        """Nodo chatbot avanzado con mensaje del sistema."""
        messages = state["messages"]

        # Agregar mensaje del sistema si no existe
        if not messages or not any(msg.content == system_message for msg in messages):
            from langchain_core.messages import SystemMessage
            system_msg = SystemMessage(content=system_message)
            messages = [system_msg] + messages

        try:
            response = llm_with_tools.invoke(messages)
            return {"messages": [response]}

        except Exception as e:
            from langchain_core.messages import AIMessage
            error_message = AIMessage(
                content=f"ERROR: Error en chatbot avanzado: {str(e)}"
            )
            return {"messages": [error_message]}

    # Crear el StateGraph
    graph_builder = StateGraph(State)

    # Agregar nodos
    graph_builder.add_node("chatbot", advanced_chatbot)
    graph_builder.add_node("tools", tool_execution_node)

    # Configurar flujo
    graph_builder.add_edge(START, "chatbot")
    graph_builder.add_conditional_edges(
        "chatbot",
        route_tools,
        {
            "tools": "tools",
            "__end__": END,
        }
    )
    graph_builder.add_edge("tools", "chatbot")

    # Compilar el grafo
    return graph_builder.compile()


class ToolsGraphManager:
    """
    Gestor para grafos con herramientas integradas.
    """

    def __init__(self):
        self._graphs = {}
        self._available_tools = None

    def get_available_tools(self) -> List[BaseTool]:
        """Obtiene y cachea las herramientas disponibles."""
        if self._available_tools is None:
            self._available_tools = get_available_tools()
        return self._available_tools

    def get_basic_tools_graph(self) -> CompiledStateGraph:
        """Obtiene el grafo básico con herramientas."""
        if "basic_tools" not in self._graphs:
            tools = self.get_available_tools()
            self._graphs["basic_tools"] = create_agent_with_tools_graph(tools)
        return self._graphs["basic_tools"]

    def get_advanced_tools_graph(self) -> CompiledStateGraph:
        """Obtiene el grafo avanzado con herramientas."""
        if "advanced_tools" not in self._graphs:
            tools = self.get_available_tools()
            self._graphs["advanced_tools"] = create_advanced_agent_graph(tools)
        return self._graphs["advanced_tools"]

    def get_custom_tools_graph(self, tools: List[BaseTool], system_message: str = None) -> CompiledStateGraph:
        """
        Crea un grafo con herramientas personalizadas.

        Args:
            tools: Lista personalizada de herramientas
            system_message: Mensaje del sistema personalizado

        Returns:
            CompiledStateGraph: Grafo personalizado
        """
        return create_advanced_agent_graph(tools, system_message)

    def test_tools_integration(self) -> dict:
        """
        Prueba la integración de herramientas en el grafo.

        Returns:
            Dict con resultados de las pruebas
        """
        test_results = {
            "tools_available": len(self.get_available_tools()),
            "graph_creation": False,
            "tool_binding": False,
            "routing_logic": False
        }

        try:
            # Probar creación del grafo
            graph = self.get_basic_tools_graph()
            test_results["graph_creation"] = True

            # Probar que el grafo tiene los nodos esperados
            graph_info = graph.get_graph()
            expected_nodes = {"__start__", "chatbot", "tools", "__end__"}
            actual_nodes = set(graph_info.nodes)

            if expected_nodes.issubset(actual_nodes):
                test_results["routing_logic"] = True

            # Probar vinculación de herramientas
            tools = self.get_available_tools()
            if tools and len(tools) > 0:
                test_results["tool_binding"] = True

        except Exception as e:
            test_results["error"] = str(e)

        return test_results

    def get_graph_stats(self) -> dict:
        """Obtiene estadísticas de los grafos creados."""
        return {
            "cached_graphs": len(self._graphs),
            "available_tools": len(self.get_available_tools()) if self._available_tools else 0,
            "graph_types": list(self._graphs.keys())
        }

    def clear_cache(self):
        """Limpia la caché de grafos."""
        self._graphs = {}
        self._available_tools = None


# Instancia global del gestor de grafos con herramientas
tools_graph_manager = ToolsGraphManager()