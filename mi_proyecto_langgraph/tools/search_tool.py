"""
Herramienta de búsqueda web usando Tavily API nativa.
Permite al chatbot consultar información actualizada de internet.
"""

import os
from typing import Optional, Dict, Any, List
from langchain_core.tools import tool
from datetime import datetime
try:
    from tavily import TavilyClient
except ImportError:
    TavilyClient = None


@tool
def web_search(query: str, max_results: int = 3) -> str:
    """
    Busca información actualizada en internet usando Tavily Search API nativa.

    Args:
        query: Consulta de búsqueda
        max_results: Número máximo de resultados (default: 3)

    Returns:
        String con los resultados de búsqueda formateados
    """
    try:
        # Verificar que Tavily esté disponible
        if TavilyClient is None:
            return "ERROR: tavily-python no está instalado. Ejecuta: pip install tavily-python"

        # Obtener API key de las variables de entorno
        api_key = os.getenv("TAVILY_API_KEY")
        if not api_key:
            return "ERROR: TAVILY_API_KEY no configurada. No puedo realizar búsquedas web."

        # Crear cliente de Tavily
        client = TavilyClient(api_key=api_key)

        # Realizar búsqueda con parámetros optimizados
        search_params = {
            "query": query,
            "search_depth": "advanced",
            "max_results": max_results,
            "include_answer": True,
            "include_raw_content": False,
            "include_images": False
        }

        response = client.search(**search_params)

        if not response or not response.get('results'):
            return f"No encontré resultados para: {query}"

        # Formatear resultados
        formatted_results = f"**Resultados de búsqueda para:** {query}\n"
        formatted_results += f"**Búsqueda realizada:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"

        # Procesar answer si está disponible
        if response.get('answer'):
            formatted_results += f"**Respuesta directa:** {response['answer']}\n\n"

        # Procesar cada resultado
        results = response.get('results', [])
        for i, result in enumerate(results, 1):
            title = result.get('title', 'Sin título')
            content = result.get('content', 'Sin contenido')
            url = result.get('url', 'Sin URL')

            formatted_results += f"**{i}. {title}**\n"
            formatted_results += f"{content}\n"
            formatted_results += f"Fuente: {url}\n\n"

        formatted_results += "*Información obtenida de búsqueda web actualizada con Tavily*"
        return formatted_results

    except Exception as e:
        error_msg = f"ERROR en búsqueda web: {str(e)}"
        print(f"Error en web_search: {e}")  # Para debugging
        return error_msg


@tool
def get_current_date() -> str:
    """
    Obtiene la fecha y hora actual.

    Returns:
        String con la fecha y hora actual formateada
    """
    try:
        now = datetime.now()
        formatted_date = now.strftime("%Y-%m-%d %H:%M:%S")
        day_name = now.strftime("%A")
        month_name = now.strftime("%B")

        return (f"**Fecha y hora actual:**\n"
                f"• {day_name}, {now.day} de {month_name} de {now.year}\n"
                f"• Hora: {now.strftime('%H:%M:%S')}\n"
                f"• Formato ISO: {formatted_date}")

    except Exception as e:
        return f"ERROR obteniendo fecha actual: {str(e)}"


@tool
def search_news(query: str, max_results: int = 3) -> str:
    """
    Busca noticias recientes sobre un tema específico.

    Args:
        query: Tema de búsqueda de noticias
        max_results: Número máximo de resultados (default: 3)

    Returns:
        String con noticias recientes formateadas
    """
    try:
        # Agregar términos de búsqueda específicos para noticias
        news_query = f"{query} noticias recientes 2024"

        # Usar la función de búsqueda web con query modificada
        results = web_search(news_query, max_results)

        # Personalizar el formato para noticias
        if results.startswith("**Resultados"):
            results = results.replace("**Resultados de búsqueda para:**", "**Noticias recientes sobre:**")
            results = results.replace("*Información obtenida de búsqueda web actualizada*",
                                    "*Noticias obtenidas de fuentes web actualizadas*")

        return results

    except Exception as e:
        return f"ERROR en búsqueda de noticias: {str(e)}"


def get_available_tools():
    """
    Retorna lista de herramientas disponibles para vincular al LLM.

    Returns:
        Lista de herramientas configuradas
    """
    return [web_search, get_current_date, search_news]


def test_tavily_connection() -> bool:
    """
    Prueba la conexión con Tavily API usando el cliente nativo.

    Returns:
        True si la conexión es exitosa, False en caso contrario
    """
    try:
        # Verificar que Tavily esté disponible
        if TavilyClient is None:
            print("ERROR: tavily-python no está instalado")
            return False

        api_key = os.getenv("TAVILY_API_KEY")
        if not api_key:
            print("ERROR: TAVILY_API_KEY no configurada")
            return False

        # Crear cliente y probar conexión
        client = TavilyClient(api_key=api_key)

        # Hacer una búsqueda simple de prueba
        response = client.search(
            query="test connection",
            max_results=1,
            search_depth="basic"
        )

        if response and response.get('results'):
            print("SUCCESS: Conexión con Tavily exitosa")
            return True
        else:
            print("ERROR: Respuesta vacía de Tavily")
            return False

    except Exception as e:
        print(f"ERROR probando conexión Tavily: {e}")
        return False