"""
Nodo principal del chatbot para el proyecto LangGraph.
Este nodo maneja la lógica de invocación del LLM y procesamiento de mensajes.
"""

from typing import Dict, Any
from langchain_core.messages import HumanMessage, AIMessage
from config import config
from state import State


def chatbot_node(state: State) -> Dict[str, Any]:
    """
    Nodo principal del chatbot que procesa mensajes e invoca el LLM.

    Este nodo:
    1. Recibe el estado actual con los mensajes
    2. Invoca el LLM (Claude 3 Haiku) con el historial
    3. Retorna la respuesta del LLM como actualización del estado

    Args:
        state: Estado actual del grafo que contiene los mensajes

    Returns:
        Dict con la actualización del estado (nuevo mensaje del AI)
    """

    # Obtener mensajes del estado
    messages = state["messages"]

    # Obtener el LLM configurado
    llm = config.get_llm()

    try:
        # Invocar el LLM con todos los mensajes del historial
        response = llm.invoke(messages)

        # Retornar la respuesta como actualización del estado
        return {"messages": [response]}

    except Exception as e:
        # En caso de error, retornar mensaje de error
        error_message = AIMessage(
            content=f"Lo siento, ocurrió un error al procesar tu mensaje: {str(e)}"
        )
        return {"messages": [error_message]}


def create_system_message() -> str:
    """
    Crea el mensaje del sistema que define el comportamiento del chatbot.

    Returns:
        String con las instrucciones del sistema para el LLM
    """
    return """Eres un asistente IA útil y amigable creado con LangGraph y Claude 3 Haiku.

Características:
- Respondes de manera clara y concisa
- Eres útil y profesional
- Puedes ayudar con una amplia variedad de tareas
- Si no sabes algo, lo admites honestamente

Tu objetivo es ser un asistente conversacional efectivo y agradable."""


def create_chatbot_with_system_message(system_message: str = None):
    """
    Crea una versión del nodo chatbot con mensaje del sistema.

    Args:
        system_message: Mensaje del sistema opcional. Si no se proporciona,
                       usa el mensaje por defecto.

    Returns:
        Función del nodo chatbot con mensaje del sistema configurado
    """

    if system_message is None:
        system_message = create_system_message()

    def chatbot_with_system(state: State) -> Dict[str, Any]:
        """
        Nodo chatbot que incluye mensaje del sistema.

        Args:
            state: Estado actual del grafo

        Returns:
            Dict con la actualización del estado
        """
        messages = state["messages"]

        # Si no hay mensajes o el primero no es del sistema, agregar mensaje del sistema
        if not messages or messages[0].content != system_message:
            from langchain_core.messages import SystemMessage
            system_msg = SystemMessage(content=system_message)
            messages = [system_msg] + messages

        # Obtener LLM y procesar
        llm = config.get_llm()

        try:
            response = llm.invoke(messages)
            return {"messages": [response]}

        except Exception as e:
            error_message = AIMessage(
                content=f"Lo siento, ocurrió un error: {str(e)}"
            )
            return {"messages": [error_message]}

    return chatbot_with_system