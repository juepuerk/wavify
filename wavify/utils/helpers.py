import os
import re

def sanitize_name(name: str) -> str:
    """
    Limpia un nombre de archivo o carpeta eliminando caracteres no permitidos en Windows.
    """
    if not name:
        return "Unknown"
    # Eliminar caracteres prohibidos: < > : " / \ | ? *
    sanitized = re.sub(r'[<>:"/\\|?*]', '', name)
    # Eliminar espacios y puntos al final (no permitidos en carpetas de Windows)
    sanitized = sanitized.strip().rstrip('.')
    return sanitized if sanitized else "Unknown"

def format_size(size_bytes: int) -> str:
    """
    Convierte bytes a formato legible (KB, MB, GB).
    """
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size_bytes < 1024:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024
    return f"{size_bytes:.1f} PB"

def get_audio_extensions() -> list:
    """
    Retorna la lista de extensiones de audio soportadas.
    """
    return ['.mp3', '.flac', '.ogg', '.wav', '.m4a', '.aac']
