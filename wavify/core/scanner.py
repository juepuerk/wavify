import os
import hashlib
from typing import List, Dict, Tuple

class Scanner:
    """
    Clase encargada de escanear directorios y detectar archivos duplicados mediante MD5.
    """
    
    def __init__(self, stop_event=None):
        self.stop_event = stop_event
        self.audio_extensions = ['.mp3', '.flac', '.ogg', '.wav', '.m4a', '.aac']

    def calculate_md5(self, file_path: str, chunk_size: int = 1048576) -> str:
        """
        Calcula el hash MD5 de un archivo por trozos para no saturar la RAM.
        """
        hash_md5 = hashlib.md5()
        try:
            with open(file_path, "rb") as f:
                for chunk in iter(lambda: f.read(chunk_size), b""):
                    if self.stop_event and self.stop_event.is_set():
                        return ""
                    hash_md5.update(chunk)
            return hash_md5.hexdigest()
        except (PermissionError, FileNotFoundError):
            return ""

    def scan_directory(self, root_path: str) -> List[str]:
        """
        Retorna una lista de todos los archivos de audio en el directorio.
        """
        files_found = []
        for root, _, files in os.walk(root_path):
            if self.stop_event and self.stop_event.is_set():
                break
            for file in files:
                ext = os.path.splitext(file)[1].lower()
                if ext in self.audio_extensions:
                    files_found.append(os.path.join(root, file))
        return files_found

    def find_duplicates(self, root_path: str, progress_callback=None) -> Dict[str, List[str]]:
        """
        Escanea y agrupa archivos por su hash MD5.
        """
        files = self.scan_directory(root_path)
        hashes: Dict[str, List[str]] = {}
        total = len(files)

        for i, file_path in enumerate(files):
            if self.stop_event and self.stop_event.is_set():
                break
            
            file_hash = self.calculate_md5(file_path)
            if not file_hash:
                continue

            if file_hash not in hashes:
                hashes[file_hash] = []
            hashes[file_hash].append(file_path)

            if progress_callback:
                progress_callback(i + 1, total, os.path.basename(file_path))

        # Filtrar solo aquellos que tienen más de una copia
        return {h: paths for h, paths in hashes.items() if len(paths) > 1}
