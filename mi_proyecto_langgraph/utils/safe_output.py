"""
Utilidades para manejo seguro de salida con emojis en cualquier sistema.
Soluciona problemas de codificación Unicode en Windows y otros sistemas.
"""

import sys
from typing import Any


def safe_print(text: Any, **kwargs) -> None:
    """
    Print seguro que maneja emojis y caracteres Unicode en cualquier sistema.

    Maneja automáticamente errores de codificación en sistemas Windows
    que usan cp1252 u otras codificaciones que no soportan emojis.

    Args:
        text: Texto a imprimir (puede contener emojis)
        **kwargs: Argumentos adicionales para print()
    """
    try:
        # Intentar print normal primero
        print(text, **kwargs)
    except UnicodeEncodeError:
        # Si falla, usar manejo seguro de caracteres problemáticos
        safe_text = str(text).encode('cp1252', 'replace').decode('cp1252')
        print(safe_text, **kwargs)


def safe_format(text: str, *args, **kwargs) -> str:
    """
    Format string seguro que maneja emojis.

    Args:
        text: String template con emojis
        *args, **kwargs: Argumentos para format()

    Returns:
        String formateado seguro para cualquier sistema
    """
    try:
        formatted = text.format(*args, **kwargs)
        # Verificar que se puede codificar
        formatted.encode('cp1252', 'strict')
        return formatted
    except (UnicodeEncodeError, UnicodeDecodeError):
        # Si hay problemas, usar reemplazo seguro
        safe_text = text.encode('cp1252', 'replace').decode('cp1252')
        return safe_text.format(*args, **kwargs)


def get_safe_emoji_replacement(emoji: str) -> str:
    """
    Obtiene un reemplazo de texto seguro para emojis específicos.

    Args:
        emoji: Emoji a reemplazar

    Returns:
        Texto de reemplazo apropiado
    """
    emoji_map = {
        "🔀": "ROUTING:",
        "🐛": "DEBUG:",
        "🤖": "BOT:",
        "🚀": "ROCKET:",
        "📋": "LIST:",
        "✅": "SUCCESS:",
        "❌": "ERROR:",
        "⏳": "PENDING:",
        "⚠️": "WARNING:",
        "🔧": "TOOLS:",
        "🌟": "ENHANCED:",
        "🔍": "SEARCH:",
        "💬": "CHAT:",
        "📊": "STATS:",
        "🎯": "TARGET:",
        "🎉": "CELEBRATION:",
        "👤": "USER:",
        "👋": "WAVE:",
        "🧪": "TEST:",
        "📦": "PACKAGE:",
        "🎨": "ART:",
        "📈": "GRAPH:"
    }

    return emoji_map.get(emoji, "[EMOJI]")


def clean_text_for_windows(text: str) -> str:
    """
    Limpia texto para ser compatible con sistemas Windows.

    Args:
        text: Texto que puede contener emojis

    Returns:
        Texto limpio compatible con cp1252
    """
    try:
        # Intentar codificar con cp1252 para detectar problemas
        text.encode('cp1252', 'strict')
        return text
    except UnicodeEncodeError:
        # Si hay problemas, reemplazar caracteres problemáticos
        return text.encode('cp1252', 'replace').decode('cp1252')


class SafeLogger:
    """
    Logger seguro que maneja emojis automáticamente.
    """

    def __init__(self, name: str = "SafeLogger"):
        self.name = name

    def info(self, message: str) -> None:
        """Log info message de forma segura."""
        safe_print(f"[INFO] {message}")

    def error(self, message: str) -> None:
        """Log error message de forma segura."""
        safe_print(f"[ERROR] {message}")

    def warning(self, message: str) -> None:
        """Log warning message de forma segura."""
        safe_print(f"[WARNING] {message}")

    def debug(self, message: str) -> None:
        """Log debug message de forma segura."""
        safe_print(f"[DEBUG] {message}")


# Instancia global del logger seguro
safe_logger = SafeLogger()