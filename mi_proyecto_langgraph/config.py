"""
Configuración central para el proyecto LangGraph.
Este archivo maneja la inicialización de LLMs, herramientas y otros componentes.
"""

import os
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from typing import Optional, List
from langchain_core.tools import BaseTool

# Cargar variables de entorno
load_dotenv()


class Config:
    """Clase de configuración central para el proyecto."""

    def __init__(self):
        self.anthropic_api_key = os.getenv("ANTHROPIC_API_KEY")
        self.default_model = os.getenv("DEFAULT_MODEL", "claude-3-haiku-20240307")
        self.tavily_api_key = os.getenv("TAVILY_API_KEY")
        self.environment = os.getenv("ENVIRONMENT", "development")
        self.log_level = os.getenv("LOG_LEVEL", "INFO")
        self.database_url = os.getenv("DATABASE_URL")

        # Validar API key requerida
        if not self.anthropic_api_key:
            raise ValueError(
                "ANTHROPIC_API_KEY no encontrada. "
                "Por favor, configura tu API key en el archivo .env"
            )

    def get_llm(self, model: Optional[str] = None, **kwargs) -> ChatAnthropic:
        """
        Inicializa y retorna una instancia de ChatAnthropic.

        Args:
            model: Nombre del modelo a usar. Si no se especifica, usa el modelo por defecto.
            **kwargs: Argumentos adicionales para ChatAnthropic.

        Returns:
            Instancia configurada de ChatAnthropic.
        """
        model_name = model or self.default_model

        default_kwargs = {
            "model": model_name,
            "api_key": self.anthropic_api_key,
            "temperature": 0.7,
            "max_tokens": 1024,
        }

        # Sobrescribir con kwargs proporcionados
        default_kwargs.update(kwargs)

        return ChatAnthropic(**default_kwargs)

    def get_llm_with_tools(self, tools: List[BaseTool], model: Optional[str] = None, **kwargs) -> ChatAnthropic:
        """
        Inicializa LLM con herramientas vinculadas usando bind_tools.

        Args:
            tools: Lista de herramientas a vincular al LLM
            model: Nombre del modelo a usar
            **kwargs: Argumentos adicionales para ChatAnthropic

        Returns:
            ChatAnthropic con herramientas vinculadas
        """
        llm = self.get_llm(model, **kwargs)

        if tools:
            return llm.bind_tools(tools)
        return llm

    def validate_tavily_config(self) -> bool:
        """
        Valida que la configuración de Tavily esté correcta.

        Returns:
            True si Tavily está configurado correctamente
        """
        if not self.tavily_api_key:
            print("WARNING:  TAVILY_API_KEY no configurada. Las funciones de búsqueda web no estarán disponibles.")
            return False

        if not self.tavily_api_key.startswith("tvly-"):
            print("WARNING:  TAVILY_API_KEY parece no ser válida (debería empezar con 'tvly-')")
            return False

        print("SUCCESS: Configuración de Tavily validada")
        return True

    def get_available_tools(self) -> List[str]:
        """
        Retorna lista de herramientas disponibles según la configuración.

        Returns:
            Lista de nombres de herramientas disponibles
        """
        available_tools = ["get_current_date"]  # Siempre disponible

        if self.validate_tavily_config():
            available_tools.extend(["web_search", "search_news"])

        return available_tools

    def test_llm_connection(self) -> bool:
        """
        Prueba la conexión con el LLM.

        Returns:
            True si la conexión es exitosa
        """
        try:
            llm = self.get_llm()
            # Hacer una invocación simple de prueba
            response = llm.invoke("Test de conexión - responde brevemente")

            if response and hasattr(response, 'content'):
                print("SUCCESS: Conexión con Anthropic Claude exitosa")
                return True
            else:
                print("ERROR: Respuesta inesperada del LLM")
                return False

        except Exception as e:
            print(f"ERROR: Error conectando con el LLM: {e}")
            return False

    def test_tools_availability(self) -> dict:
        """
        Prueba la disponibilidad de todas las herramientas configuradas.

        Returns:
            Dict con el estado de cada herramienta
        """
        tools_status = {}

        # Probar fecha actual (siempre disponible)
        try:
            from tools.search_tool import get_current_date
            result = get_current_date.invoke({})
            tools_status["get_current_date"] = "SUCCESS: Disponible"
        except Exception as e:
            tools_status["get_current_date"] = f"ERROR: Error: {e}"

        # Probar herramientas de búsqueda web
        if self.validate_tavily_config():
            try:
                from tools.search_tool import test_tavily_connection
                if test_tavily_connection():
                    tools_status["web_search"] = "SUCCESS: Disponible"
                    tools_status["search_news"] = "SUCCESS: Disponible"
                else:
                    tools_status["web_search"] = "ERROR: Error de conexión Tavily"
                    tools_status["search_news"] = "ERROR: Error de conexión Tavily"
            except Exception as e:
                tools_status["web_search"] = f"ERROR: Error: {e}"
                tools_status["search_news"] = f"ERROR: Error: {e}"
        else:
            tools_status["web_search"] = "WARNING:  Tavily no configurado"
            tools_status["search_news"] = "WARNING:  Tavily no configurado"

        return tools_status

    def is_development(self) -> bool:
        """Retorna True si estamos en entorno de desarrollo."""
        return self.environment.lower() == "development"

    def is_production(self) -> bool:
        """Retorna True si estamos en entorno de producción."""
        return self.environment.lower() == "production"

    def get_config_summary(self) -> dict:
        """
        Retorna un resumen de la configuración actual.

        Returns:
            Dict con información de configuración
        """
        return {
            "model": self.default_model,
            "environment": self.environment,
            "anthropic_configured": bool(self.anthropic_api_key),
            "tavily_configured": bool(self.tavily_api_key),
            "database_configured": bool(self.database_url),
            "available_tools": self.get_available_tools()
        }


# Instancia global de configuración
config = Config()