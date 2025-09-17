"""
Script principal para ejecutar el chatbot LangGraph.
Este archivo sirve como punto de entrada para probar y ejecutar el proyecto.
"""

import sys
import os
from typing import Dict, Any, Optional
from langchain_core.messages import HumanMessage
from config import config
from state import State
from graphs.main_agent_graph import graph_manager
from graphs.agent_with_tools_graph import tools_graph_manager
from utils.visualization import visualize_graph, print_graph_info, demo_visualization
from utils.safe_output import safe_print


def print_welcome():
    """Imprime mensaje de bienvenida."""
    print("=" * 60)
    safe_print("🤖 Chatbot LangGraph - Claude 3 Haiku")
    safe_print("🚀 Proyecto de IA Conversacional Avanzado")
    print("=" * 60)
    print()


def print_project_status():
    """Imprime el estado actual del proyecto."""
    safe_print("📋 Estado del Proyecto:")
    safe_print("✅ Fase 1: Configuración del Entorno y Estructura Básica - COMPLETADA")
    safe_print("✅ Fase 2: Desarrollo del Chatbot Básico con StateGraph - COMPLETADA")
    safe_print("✅ Fase 3: Integración de Herramientas (Tools) - COMPLETADA")
    safe_print("⏳ Fase 4: Implementación de Sistema de Memoria - PENDIENTE")
    safe_print("⏳ Fase 5: Funcionalidades Avanzadas - PENDIENTE")
    safe_print("⏳ Fase 6: Subgrafos y Arquitectura Multi-Agente - PENDIENTE")
    safe_print("⏳ Fase 7: Persistencia y Optimización - PENDIENTE")
    safe_print("⏳ Fase 8: Testing y Documentación - PENDIENTE")
    print()


def test_configuration():
    """Prueba la configuración del proyecto."""
    safe_print("🔧 Probando configuración...")

    try:
        # Probar inicialización del LLM
        llm = config.get_llm()
        safe_print(f"✅ LLM inicializado: {config.default_model}")
        safe_print(f"✅ Entorno: {config.environment}")

        # Probar esquema de estado
        test_state: State = {"messages": []}
        safe_print("✅ Esquema de estado definido correctamente")

        # Probar creación del grafo
        graph = graph_manager.get_basic_graph()
        safe_print("✅ Grafo básico creado exitosamente")

        # Probar herramientas disponibles
        tools_status = config.test_tools_availability()
        tools_available = sum(1 for status in tools_status.values() if "✅" in status)
        safe_print(f"✅ Herramientas disponibles: {tools_available}/{len(tools_status)}")

        safe_print("✅ Configuración exitosa!")
        return True

    except Exception as e:
        safe_print(f"❌ Error en la configuración: {e}")
        safe_print("\n🔍 Soluciones posibles:")
        print("1. Verifica que tu ANTHROPIC_API_KEY esté configurada en .env")
        print("2. Instala las dependencias: pip install -r requirements.txt")
        print("3. Verifica que el archivo .env esté en el directorio correcto")
        return False


def show_menu():
    """Muestra el menú de opciones."""
    safe_print("\n🎯 ¿Qué te gustaría hacer?")
    safe_print("1. 💬 Chatear con el bot básico")
    safe_print("2. 🌟 Chatear con el bot mejorado")
    safe_print("3. 🔍 Chatear con búsqueda web (Tavily)")
    safe_print("4. 🚀 Chatear con agente avanzado + web")
    safe_print("5. 📊 Ver estructura de grafos")
    safe_print("6. 🔧 Probar herramientas individualmente")
    safe_print("7. 🎨 Demo de visualización")
    safe_print("8. 🧪 Prueba rápida del LLM")
    safe_print("9. ❌ Salir")
    print()


def quick_llm_test():
    """Realiza una prueba rápida del LLM."""
    safe_print("🧪 Prueba rápida del LLM...")
    print("-" * 40)

    try:
        graph = graph_manager.get_basic_graph()

        # Crear mensaje de prueba
        test_message = HumanMessage(content="¡Hola! ¿Cómo estás?")
        initial_state = {"messages": [test_message]}

        safe_print("👤 Usuario: ¡Hola! ¿Cómo estás?")
        safe_print("🤖 Bot: ", end="", flush=True)

        # Invocar el grafo
        result = graph.invoke(initial_state)

        # Obtener la respuesta
        ai_message = result["messages"][-1]
        print(ai_message.content)

        print("-" * 40)
        safe_print("✅ Prueba exitosa!")

    except Exception as e:
        print(f"❌ Error en la prueba: {e}")


def test_tools_individually():
    """Prueba las herramientas de forma individual."""
    safe_print("\n🔧 Prueba Individual de Herramientas")
    print("=" * 50)

    # Mostrar estado de herramientas
    tools_status = config.test_tools_availability()

    print("📋 Estado de herramientas:")
    for tool_name, status in tools_status.items():
        print(f"  • {tool_name}: {status}")

    safe_print("\n🧪 Pruebas específicas:")

    # Probar fecha actual
    print("1️⃣ Probando get_current_date...")
    try:
        from tools.search_tool import get_current_date
        result = get_current_date()
        safe_print(f"✅ Resultado: {result}")
    except Exception as e:
        safe_print(f"❌ Error: {e}")

    # Probar búsqueda web
    if config.validate_tavily_config():
        print("\n2️⃣ Probando web_search...")
        try:
            from tools.search_tool import web_search
            result = web_search("Python programming", max_results=2)
            safe_print(f"✅ Búsqueda exitosa (mostrando primeros 200 caracteres):")
            print(f"   {result[:200]}...")
        except Exception as e:
            print(f"❌ Error en búsqueda: {e}")
    else:
        print("\n2️⃣ ⚠️ Búsqueda web no disponible (Tavily no configurado)")


def chat_with_web_search():
    """Chat con capacidades de búsqueda web básica."""
    print("\n🔍 Chat con Búsqueda Web")
    print("Escribe 'salir', 'exit' o 'quit' para terminar")
    print("=" * 50)

    try:
        graph = tools_graph_manager.get_basic_tools_graph()
        conversation_state = {"messages": []}

        while True:
            user_input = input("\n👤 Tú: ").strip()

            if user_input.lower() in ['salir', 'exit', 'quit', '']:
                print("\n👋 ¡Hasta luego!")
                break

            human_message = HumanMessage(content=user_input)
            conversation_state["messages"].append(human_message)

            try:
                safe_print("🤖 Bot: ", end="", flush=True)
                result = graph.invoke(conversation_state)

                ai_message = result["messages"][-1]
                print(ai_message.content)

                conversation_state = result

            except Exception as e:
                safe_print(f"❌ Error: {e}")
                conversation_state["messages"].pop()

    except KeyboardInterrupt:
        print("\n\n👋 Chat terminado por el usuario.")
    except Exception as e:
        print(f"\n❌ Error en el chat: {e}")


def chat_with_advanced_agent():
    """Chat con agente avanzado y búsqueda web."""
    print("\n🚀 Chat con Agente Avanzado + Web")
    print("Escribe 'salir', 'exit' o 'quit' para terminar")
    print("=" * 50)

    try:
        graph = tools_graph_manager.get_advanced_tools_graph()
        conversation_state = {"messages": []}

        while True:
            user_input = input("\n👤 Tú: ").strip()

            if user_input.lower() in ['salir', 'exit', 'quit', '']:
                print("\n👋 ¡Hasta luego!")
                break

            human_message = HumanMessage(content=user_input)
            conversation_state["messages"].append(human_message)

            try:
                safe_print("🤖 Bot: ", end="", flush=True)
                result = graph.invoke(conversation_state)

                ai_message = result["messages"][-1]
                print(ai_message.content)

                conversation_state = result

            except Exception as e:
                safe_print(f"❌ Error: {e}")
                conversation_state["messages"].pop()

    except KeyboardInterrupt:
        print("\n\n👋 Chat terminado por el usuario.")
    except Exception as e:
        print(f"\n❌ Error en el chat: {e}")


def interactive_chat(use_enhanced: bool = False):
    """Inicia una sesión de chat interactivo."""

    graph_type = "mejorado" if use_enhanced else "básico"
    print(f"\n💬 Chat Interactivo ({graph_type})")
    print("Escribe 'salir', 'exit' o 'quit' para terminar")
    print("=" * 50)

    try:
        # Seleccionar grafo
        if use_enhanced:
            graph = graph_manager.get_enhanced_graph()
        else:
            graph = graph_manager.get_basic_graph()

        # Inicializar estado de la conversación
        conversation_state = {"messages": []}

        while True:
            # Obtener entrada del usuario
            user_input = input("\n👤 Tú: ").strip()

            # Verificar comandos de salida
            if user_input.lower() in ['salir', 'exit', 'quit', '']:
                print("\n👋 ¡Hasta luego!")
                break

            # Crear mensaje humano
            human_message = HumanMessage(content=user_input)

            # Actualizar estado con el mensaje del usuario
            conversation_state["messages"].append(human_message)

            try:
                # Invocar el grafo
                safe_print("🤖 Bot: ", end="", flush=True)
                result = graph.invoke(conversation_state)

                # Obtener respuesta del bot
                ai_message = result["messages"][-1]
                print(ai_message.content)

                # Actualizar estado de la conversación
                conversation_state = result

            except Exception as e:
                safe_print(f"❌ Error: {e}")
                # No actualizar el estado si hay error
                conversation_state["messages"].pop()  # Remover último mensaje

    except KeyboardInterrupt:
        print("\n\n👋 Chat terminado por el usuario.")
    except Exception as e:
        print(f"\n❌ Error en el chat: {e}")


def show_graph_structure():
    """Muestra la estructura de todos los grafos."""
    print("\n📊 Estructura de Grafos")
    print("=" * 40)

    try:
        # Mostrar grafos básicos
        print("🔹 Grafo Básico (sin herramientas):")
        basic_graph = graph_manager.get_basic_graph()
        print_graph_info(basic_graph)

        print("\n🔹 Grafo Mejorado (sin herramientas):")
        enhanced_graph = graph_manager.get_enhanced_graph()
        print_graph_info(enhanced_graph)

        # Mostrar grafos con herramientas
        safe_print("\n🔧 Grafo con Herramientas Básico:")
        tools_basic_graph = tools_graph_manager.get_basic_tools_graph()
        print_graph_info(tools_basic_graph)

        print("\n🚀 Grafo con Herramientas Avanzado:")
        tools_advanced_graph = tools_graph_manager.get_advanced_tools_graph()
        print_graph_info(tools_advanced_graph)

        # Estadísticas de herramientas
        print("\n📈 Estadísticas:")
        tools_stats = tools_graph_manager.get_graph_stats()
        print(f"  • Grafos en caché: {tools_stats['cached_graphs']}")
        print(f"  • Herramientas disponibles: {tools_stats['available_tools']}")

        # Intentar visualización
        print("\n🎨 Generando visualización del grafo con herramientas...")
        visualize_graph(tools_basic_graph, output_path="graph_with_tools.png")

    except Exception as e:
        safe_print(f"❌ Error al mostrar estructura: {e}")


def main():
    """Función principal con menú interactivo."""
    print_welcome()
    print_project_status()

    # Probar configuración
    if not test_configuration():
        print("\n⚠️  Hay problemas de configuración que resolver.")
        print("\n📦 Para continuar:")
        print("1. pip install -r requirements.txt")
        print("2. Configura ANTHROPIC_API_KEY en .env")
        return

    print("\n🎉 ¡Fase 3 completada exitosamente! Ahora tienes búsqueda web 🌐")

    # Menú interactivo
    while True:
        try:
            show_menu()
            choice = input("Selecciona una opción (1-9): ").strip()

            if choice == "1":
                interactive_chat(use_enhanced=False)
            elif choice == "2":
                interactive_chat(use_enhanced=True)
            elif choice == "3":
                chat_with_web_search()
            elif choice == "4":
                chat_with_advanced_agent()
            elif choice == "5":
                show_graph_structure()
            elif choice == "6":
                test_tools_individually()
            elif choice == "7":
                demo_visualization()
            elif choice == "8":
                quick_llm_test()
            elif choice == "9":
                print("\n👋 ¡Gracias por usar LangGraph!")
                break
            else:
                safe_print("❌ Opción no válida. Intenta de nuevo.")

        except KeyboardInterrupt:
            print("\n\n👋 ¡Hasta luego!")
            break
        except Exception as e:
            safe_print(f"\n❌ Error inesperado: {e}")


if __name__ == "__main__":
    main()