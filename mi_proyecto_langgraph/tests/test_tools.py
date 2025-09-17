"""
Pruebas para herramientas y funcionalidad con búsqueda web.
Este archivo contiene tests para validar la integración de Tavily y herramientas.
"""

import pytest
import os
import sys
from unittest.mock import Mock, patch, MagicMock

# Agregar el directorio padre al path para importar módulos del proyecto
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from state import State
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage


class TestSearchTool:
    """Pruebas para las herramientas de búsqueda."""

    @patch.dict(os.environ, {'TAVILY_API_KEY': 'tvly-test-key'})
    def test_search_tool_import(self):
        """Prueba que las herramientas se puedan importar correctamente."""
        try:
            from tools.search_tool import web_search, get_current_date, search_news
            assert callable(web_search)
            assert callable(get_current_date)
            assert callable(search_news)
        except ImportError as e:
            pytest.fail(f"No se pudieron importar las herramientas: {e}")

    def test_get_current_date(self):
        """Prueba que get_current_date funcione correctamente."""
        from tools.search_tool import get_current_date

        result = get_current_date()

        assert isinstance(result, str)
        assert len(result) > 0
        assert "Fecha y hora actual" in result
        assert "2024" in result  # Asumiendo que estamos en 2024

    @patch.dict(os.environ, {'TAVILY_API_KEY': 'tvly-test-key'})
    @patch('tools.search_tool.TavilySearchResults')
    def test_web_search_success(self, mock_tavily):
        """Prueba búsqueda web exitosa."""
        from tools.search_tool import web_search

        # Mock del resultado de Tavily
        mock_tavily_instance = Mock()
        mock_tavily_instance.invoke.return_value = [
            {
                'title': 'Test Result',
                'content': 'Test content',
                'url': 'https://example.com'
            }
        ]
        mock_tavily.return_value = mock_tavily_instance

        result = web_search("test query")

        assert isinstance(result, str)
        assert "Resultados de búsqueda" in result
        assert "Test Result" in result
        assert "Test content" in result
        assert "https://example.com" in result

    @patch.dict(os.environ, {}, clear=True)
    def test_web_search_no_api_key(self):
        """Prueba búsqueda web sin API key."""
        from tools.search_tool import web_search

        result = web_search("test query")

        assert isinstance(result, str)
        assert "TAVILY_API_KEY no configurada" in result

    def test_get_available_tools(self):
        """Prueba obtener herramientas disponibles."""
        from tools.search_tool import get_available_tools

        tools = get_available_tools()

        assert isinstance(tools, list)
        assert len(tools) > 0
        # get_current_date debería estar siempre disponible
        assert any(hasattr(tool, 'name') and tool.name == 'get_current_date' for tool in tools)


class TestToolExecutionNode:
    """Pruebas para el nodo de ejecución de herramientas."""

    def test_tool_execution_node_import(self):
        """Prueba que el nodo de ejecución se pueda importar."""
        try:
            from nodes.tool_execution_node import tool_execution_node, create_tool_execution_node
            assert callable(tool_execution_node)
            assert callable(create_tool_execution_node)
        except ImportError as e:
            pytest.fail(f"No se pudo importar el nodo de ejecución: {e}")

    def test_tool_execution_manager(self):
        """Prueba el gestor de ejecución de herramientas."""
        from nodes.tool_execution_node import ToolExecutionManager
        from tools.search_tool import get_available_tools

        tools = get_available_tools()
        manager = ToolExecutionManager(tools)

        assert manager.tools == tools
        assert isinstance(manager.execution_stats, dict)
        assert "total_executions" in manager.execution_stats

    def test_execute_tool_by_name(self):
        """Prueba ejecutar herramienta por nombre."""
        from nodes.tool_execution_node import execute_tool_by_name

        # Probar herramienta de fecha (siempre disponible)
        result = execute_tool_by_name("get_current_date", {})

        assert isinstance(result, str)
        assert len(result) > 0
        # No debería empezar con error
        assert not result.startswith("❌")

    def test_execute_tool_invalid_name(self):
        """Prueba ejecutar herramienta con nombre inválido."""
        from nodes.tool_execution_node import execute_tool_by_name

        result = execute_tool_by_name("nonexistent_tool", {})

        assert isinstance(result, str)
        assert result.startswith("❌")
        assert "no encontrada" in result


class TestRoutingNode:
    """Pruebas para el nodo de enrutamiento condicional."""

    def test_routing_node_import(self):
        """Prueba que el nodo de enrutamiento se pueda importar."""
        try:
            from nodes.routing_node import route_tools, should_continue, debug_routing
            assert callable(route_tools)
            assert callable(should_continue)
            assert callable(debug_routing)
        except ImportError as e:
            pytest.fail(f"No se pudo importar el nodo de enrutamiento: {e}")

    def test_route_tools_with_tool_calls(self):
        """Prueba enrutamiento cuando hay tool_calls."""
        from nodes.routing_node import route_tools

        # Mock de AI message con tool_calls
        mock_message = Mock()
        mock_message.tool_calls = [{'name': 'web_search', 'args': {'query': 'test'}}]

        state: State = {"messages": [mock_message]}

        result = route_tools(state)
        assert result == "tools"

    def test_route_tools_without_tool_calls(self):
        """Prueba enrutamiento cuando NO hay tool_calls."""
        from nodes.routing_node import route_tools

        # AI message sin tool_calls
        ai_message = AIMessage(content="Hello, how can I help you?")
        state: State = {"messages": [ai_message]}

        result = route_tools(state)
        assert result == "__end__"

    def test_route_tools_empty_state(self):
        """Prueba enrutamiento con estado vacío."""
        from nodes.routing_node import route_tools

        state: State = {"messages": []}

        result = route_tools(state)
        assert result == "__end__"

    def test_conditional_router(self):
        """Prueba el router condicional con estadísticas."""
        from nodes.routing_node import ConditionalRouter

        router = ConditionalRouter()

        # Estado de prueba
        ai_message = AIMessage(content="No tool calls here")
        state: State = {"messages": [ai_message]}

        result = router.route_with_stats(state)

        assert result in ["tools", "__end__"]
        assert router.routing_stats["total_routes"] == 1

    def test_debug_routing(self):
        """Prueba función de debug del enrutamiento."""
        from nodes.routing_node import debug_routing

        ai_message = AIMessage(content="Test message for debugging")
        state: State = {"messages": [ai_message]}

        debug_info = debug_routing(state)

        assert isinstance(debug_info, str)
        assert "Debug de Enrutamiento" in debug_info
        assert "Total de mensajes: 1" in debug_info


class TestAgentWithToolsGraph:
    """Pruebas para el grafo con herramientas integradas."""

    @patch.dict(os.environ, {'ANTHROPIC_API_KEY': 'test-key', 'TAVILY_API_KEY': 'tvly-test-key'})
    def test_tools_graph_manager_import(self):
        """Prueba que el gestor de grafos con herramientas se pueda importar."""
        try:
            from graphs.agent_with_tools_graph import tools_graph_manager, ToolsGraphManager
            assert isinstance(tools_graph_manager, ToolsGraphManager)
        except ImportError as e:
            pytest.fail(f"No se pudo importar el gestor de grafos: {e}")

    @patch.dict(os.environ, {'ANTHROPIC_API_KEY': 'test-key', 'TAVILY_API_KEY': 'tvly-test-key'})
    @patch('graphs.agent_with_tools_graph.get_available_tools')
    @patch('config.config.get_llm_with_tools')
    def test_create_basic_tools_graph(self, mock_get_llm, mock_get_tools):
        """Prueba creación del grafo básico con herramientas."""
        from graphs.agent_with_tools_graph import create_agent_with_tools_graph

        # Mock de herramientas
        mock_tools = [Mock(name='mock_tool')]
        mock_get_tools.return_value = mock_tools

        # Mock del LLM
        mock_llm = Mock()
        mock_get_llm.return_value = mock_llm

        try:
            graph = create_agent_with_tools_graph(mock_tools)
            assert graph is not None

            # Verificar que el grafo tiene los nodos esperados
            graph_info = graph.get_graph()
            nodes = set(graph_info.nodes)
            expected_nodes = {"__start__", "chatbot", "tools", "__end__"}
            assert expected_nodes.issubset(nodes)

        except Exception as e:
            pytest.fail(f"Error creando grafo con herramientas: {e}")

    @patch.dict(os.environ, {'ANTHROPIC_API_KEY': 'test-key', 'TAVILY_API_KEY': 'tvly-test-key'})
    def test_tools_graph_manager_stats(self):
        """Prueba estadísticas del gestor de grafos."""
        from graphs.agent_with_tools_graph import ToolsGraphManager

        manager = ToolsGraphManager()
        stats = manager.get_graph_stats()

        assert isinstance(stats, dict)
        assert "cached_graphs" in stats
        assert "available_tools" in stats
        assert "graph_types" in stats


class TestToolsIntegration:
    """Pruebas de integración para herramientas completas."""

    @patch.dict(os.environ, {'ANTHROPIC_API_KEY': 'test-key', 'TAVILY_API_KEY': 'tvly-test-key'})
    def test_config_tools_validation(self):
        """Prueba validación de herramientas en config."""
        from config import config

        # Probar validación de Tavily
        is_valid = config.validate_tavily_config()
        assert isinstance(is_valid, bool)

        # Probar herramientas disponibles
        available_tools = config.get_available_tools()
        assert isinstance(available_tools, list)
        assert len(available_tools) > 0

    @patch.dict(os.environ, {'ANTHROPIC_API_KEY': 'test-key'})
    def test_config_tools_status(self):
        """Prueba estado de herramientas en config."""
        from config import config

        tools_status = config.test_tools_availability()

        assert isinstance(tools_status, dict)
        assert len(tools_status) > 0

        # get_current_date debería estar siempre disponible
        assert "get_current_date" in tools_status

    def test_state_compatibility(self):
        """Prueba compatibilidad del estado con herramientas."""
        from state import State
        from langchain_core.messages import HumanMessage, AIMessage

        # Crear estado de prueba
        state: State = {
            "messages": [
                HumanMessage(content="Test question"),
                AIMessage(content="Test response")
            ]
        }

        assert "messages" in state
        assert len(state["messages"]) == 2
        assert isinstance(state["messages"][0], HumanMessage)
        assert isinstance(state["messages"][1], AIMessage)


if __name__ == "__main__":
    # Ejecutar las pruebas si se ejecuta directamente
    pytest.main([__file__, "-v"])