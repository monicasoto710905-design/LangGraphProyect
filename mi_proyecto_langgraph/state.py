"""
Definición del esquema de estado para el proyecto LangGraph.
Este archivo define la estructura de datos que se pasa entre los nodos del grafo.
"""

from typing_extensions import TypedDict
from typing import Annotated, List
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage


class State(TypedDict):
    """
    Estado principal del grafo LangGraph.

    Atributos:
        messages: Lista de mensajes de la conversación.
                 Utiliza add_messages como función reductora para acumular mensajes.
    """
    messages: Annotated[List[BaseMessage], add_messages]


class AgentState(TypedDict):
    """
    Estado extendido para agentes más complejos.
    Puede usarse en fases posteriores del proyecto.

    Atributos:
        messages: Lista de mensajes de la conversación
        user_info: Información del usuario (para memoria a largo plazo)
        context: Contexto adicional de la conversación
        tools_used: Lista de herramientas utilizadas en la conversación
    """
    messages: Annotated[List[BaseMessage], add_messages]
    user_info: dict
    context: str
    tools_used: List[str]