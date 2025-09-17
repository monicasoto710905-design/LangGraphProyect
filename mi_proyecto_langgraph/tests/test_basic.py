"""
Pruebas básicas para el proyecto LangGraph.
Este archivo contiene tests para validar la funcionalidad básica del chatbot.
"""

import pytest
import os
import sys
from unittest.mock import Mock, patch

# Agregar el directorio padre al path para importar módulos del proyecto
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from state import State, AgentState
from config import Config
from langchain_core.messages import HumanMessage, AIMessage


class TestState:
    """Pruebas para los esquemas de estado."""

    def test_basic_state_structure(self):
        """Prueba que el estado básico tenga la estructura correcta."""
        state: State = {"messages": []}
        assert "messages" in state
        assert isinstance(state["messages"], list)

    def test_agent_state_structure(self):
        """Prueba que el estado del agente tenga la estructura correcta."""
        agent_state: AgentState = {
            "messages": [],
            "user_info": {},
            "context": "",
            "tools_used": []
        }

        assert "messages" in agent_state
        assert "user_info" in agent_state
        assert "context" in agent_state
        assert "tools_used" in agent_state
        assert isinstance(agent_state["messages"], list)
        assert isinstance(agent_state["user_info"], dict)
        assert isinstance(agent_state["context"], str)
        assert isinstance(agent_state["tools_used"], list)


class TestConfig:
    """Pruebas para la configuración del proyecto."""

    @patch.dict(os.environ, {'ANTHROPIC_API_KEY': 'test_key'})
    def test_config_initialization(self):
        """Prueba la inicialización de la configuración."""
        config = Config()
        assert config.anthropic_api_key == 'test_key'
        assert config.default_model == "claude-3-haiku-20240307"

    @patch.dict(os.environ, {}, clear=True)
    def test_config_missing_api_key(self):
        """Prueba que se lance excepción si falta la API key."""
        with pytest.raises(ValueError, match="ANTHROPIC_API_KEY no encontrada"):
            Config()

    @patch.dict(os.environ, {'ANTHROPIC_API_KEY': 'test_key', 'ENVIRONMENT': 'development'})
    def test_environment_detection(self):
        """Prueba la detección del entorno."""
        config = Config()
        assert config.is_development()
        assert not config.is_production()

    @patch.dict(os.environ, {'ANTHROPIC_API_KEY': 'test_key', 'ENVIRONMENT': 'production'})
    def test_production_environment(self):
        """Prueba la detección del entorno de producción."""
        config = Config()
        assert not config.is_development()
        assert config.is_production()


class TestChatbotNode:
    """Pruebas para el nodo del chatbot."""

    @patch.dict(os.environ, {'ANTHROPIC_API_KEY': 'test_key'})
    def test_chatbot_node_import(self):
        """Prueba que el nodo del chatbot se pueda importar."""
        try:
            from nodes.chatbot_node import chatbot_node, create_system_message
            assert callable(chatbot_node)
            assert callable(create_system_message)
        except ImportError as e:
            pytest.fail(f"No se pudo importar el nodo del chatbot: {e}")

    @patch.dict(os.environ, {'ANTHROPIC_API_KEY': 'test_key'})
    def test_system_message_creation(self):
        """Prueba la creación del mensaje del sistema."""
        from nodes.chatbot_node import create_system_message

        system_message = create_system_message()
        assert isinstance(system_message, str)
        assert len(system_message) > 0
        assert "asistente" in system_message.lower()


class TestGraphManager:
    """Pruebas para el gestor de grafos."""

    @patch.dict(os.environ, {'ANTHROPIC_API_KEY': 'test_key'})
    def test_graph_manager_import(self):
        """Prueba que el gestor de grafos se pueda importar."""
        try:
            from graphs.main_agent_graph import GraphManager, graph_manager
            assert isinstance(graph_manager, GraphManager)
        except ImportError as e:
            pytest.fail(f"No se pudo importar el gestor de grafos: {e}")

    @patch.dict(os.environ, {'ANTHROPIC_API_KEY': 'test_key'})
    @patch('graphs.main_agent_graph.create_basic_chatbot_graph')
    def test_basic_graph_creation(self, mock_create_graph):
        """Prueba la creación del grafo básico."""
        from graphs.main_agent_graph import GraphManager

        mock_graph = Mock()
        mock_create_graph.return_value = mock_graph

        manager = GraphManager()
        graph = manager.get_basic_graph()

        assert graph == mock_graph
        mock_create_graph.assert_called_once()

    @patch.dict(os.environ, {'ANTHROPIC_API_KEY': 'test_key'})
    @patch('graphs.main_agent_graph.create_enhanced_chatbot_graph')
    def test_enhanced_graph_creation(self, mock_create_enhanced_graph):
        """Prueba la creación del grafo mejorado."""
        from graphs.main_agent_graph import GraphManager

        mock_graph = Mock()
        mock_create_enhanced_graph.return_value = mock_graph

        manager = GraphManager()
        graph = manager.get_enhanced_graph()

        assert graph == mock_graph
        mock_create_enhanced_graph.assert_called_once()


class TestVisualization:
    """Pruebas para las utilidades de visualización."""

    def test_visualization_import(self):
        """Prueba que las utilidades de visualización se puedan importar."""
        try:
            from utils.visualization import visualize_graph, print_graph_info, demo_visualization
            assert callable(visualize_graph)
            assert callable(print_graph_info)
            assert callable(demo_visualization)
        except ImportError as e:
            pytest.fail(f"No se pudieron importar las utilidades de visualización: {e}")

    def test_demo_visualization(self):
        """Prueba que la demo de visualización funcione."""
        from utils.visualization import demo_visualization

        # Esta función solo imprime información, no debería lanzar excepción
        try:
            demo_visualization()
        except Exception as e:
            pytest.fail(f"La demo de visualización falló: {e}")


class TestMainScript:
    """Pruebas para el script principal."""

    def test_main_script_import(self):
        """Prueba que el script principal se pueda importar."""
        try:
            import main
            assert hasattr(main, 'print_welcome')
            assert hasattr(main, 'print_project_status')
            assert hasattr(main, 'test_configuration')
        except ImportError as e:
            pytest.fail(f"No se pudo importar el script principal: {e}")

    def test_welcome_message(self):
        """Prueba que el mensaje de bienvenida funcione."""
        import main

        try:
            main.print_welcome()
        except Exception as e:
            pytest.fail(f"El mensaje de bienvenida falló: {e}")

    def test_project_status(self):
        """Prueba que el estado del proyecto se muestre correctamente."""
        import main

        try:
            main.print_project_status()
        except Exception as e:
            pytest.fail(f"El estado del proyecto falló: {e}")


if __name__ == "__main__":
    # Ejecutar las pruebas si se ejecuta directamente
    pytest.main([__file__, "-v"])