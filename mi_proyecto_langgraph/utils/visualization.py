"""
Utilidades para visualización de grafos LangGraph.
Este archivo contiene funciones para mostrar y guardar diagramas de los grafos.
"""

import os
from typing import Optional
from langgraph.graph.state import CompiledStateGraph


def visualize_graph(
    graph: CompiledStateGraph,
    output_path: Optional[str] = None,
    show_graph: bool = True
) -> None:
    """
    Visualiza un grafo LangGraph usando Mermaid.

    Args:
        graph: Grafo compilado a visualizar
        output_path: Ruta donde guardar la imagen (opcional)
        show_graph: Si mostrar información del grafo en consola
    """

    try:
        if show_graph:
            print("📊 Visualizando estructura del grafo...")
            print("-" * 50)

        # Obtener representación Mermaid del grafo
        mermaid_code = graph.get_graph().draw_mermaid()

        if show_graph:
            print("🔗 Código Mermaid del grafo:")
            print(mermaid_code)
            print("-" * 50)

        # Si se especifica una ruta, intentar crear la imagen
        if output_path:
            try:
                # Intentar crear imagen PNG
                image_data = graph.get_graph().draw_mermaid_png()

                with open(output_path, "wb") as f:
                    f.write(image_data)

                print(f"✅ Diagrama guardado en: {output_path}")

            except Exception as e:
                print(f"⚠️  No se pudo crear la imagen PNG: {e}")
                print("💡 Instala graphviz para generar imágenes: pip install graphviz")

                # Guardar código Mermaid como alternativa
                mermaid_path = output_path.replace('.png', '.mmd')
                with open(mermaid_path, 'w') as f:
                    f.write(mermaid_code)

                print(f"💾 Código Mermaid guardado en: {mermaid_path}")
                print("🌐 Puedes visualizarlo en: https://mermaid.live/")

    except Exception as e:
        print(f"❌ Error al visualizar el grafo: {e}")


def print_graph_info(graph: CompiledStateGraph) -> None:
    """
    Imprime información detallada sobre el grafo.

    Args:
        graph: Grafo compilado a analizar
    """

    try:
        print("📋 Información del Grafo")
        print("=" * 40)

        # Obtener información básica del grafo
        graph_info = graph.get_graph()

        # Mostrar nodos
        print(f"🔵 Nodos ({len(graph_info.nodes)}):")
        for node in graph_info.nodes:
            print(f"  • {node}")

        # Mostrar aristas
        print(f"🔗 Aristas ({len(graph_info.edges)}):")
        for edge in graph_info.edges:
            print(f"  • {edge}")

        print("=" * 40)

    except Exception as e:
        print(f"❌ Error al obtener información del grafo: {e}")


def create_visualization_report(graph: CompiledStateGraph, filename: str = "graph_report.md") -> None:
    """
    Crea un reporte de visualización en Markdown.

    Args:
        graph: Grafo compilado
        filename: Nombre del archivo de reporte
    """

    try:
        # Obtener información del grafo
        graph_info = graph.get_graph()
        mermaid_code = graph_info.draw_mermaid()

        # Crear contenido del reporte
        report_content = f"""# Reporte de Visualización del Grafo

## Información General

- **Fecha de generación**: {import_datetime()}
- **Número de nodos**: {len(graph_info.nodes)}
- **Número de aristas**: {len(graph_info.edges)}

## Nodos

{chr(10).join([f"- `{node}`" for node in graph_info.nodes])}

## Aristas

{chr(10).join([f"- `{edge}`" for edge in graph_info.edges])}

## Diagrama Mermaid

```mermaid
{mermaid_code}
```

## Visualización Online

Puedes copiar el código Mermaid anterior y visualizarlo en [Mermaid Live Editor](https://mermaid.live/).

---

*Generado automáticamente por el proyecto LangGraph*
"""

        # Guardar el reporte
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(report_content)

        print(f"📄 Reporte de visualización guardado en: {filename}")

    except Exception as e:
        print(f"❌ Error al crear el reporte: {e}")


def import_datetime():
    """Importa datetime de manera segura."""
    try:
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    except:
        return "Fecha no disponible"


def demo_visualization():
    """
    Función de demostración para probar la visualización.
    """
    print("🧪 Demo de Visualización")
    print("Esta función estará disponible después de instalar las dependencias.")
    print("\n📦 Para usar la visualización completa, ejecuta:")
    print("pip install -r requirements.txt")
    print("\n🎯 Luego podrás:")
    print("1. Ver diagramas del grafo en consola")
    print("2. Guardar imágenes PNG del grafo")
    print("3. Generar reportes de visualización")
    print("4. Exportar código Mermaid para visualización online")