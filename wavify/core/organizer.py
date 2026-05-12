import os
import shutil
from typing import Callable, Optional
from core.scanner import Scanner
from core.tagger import Tagger
from core.musicbrainz import MusicBrainzClient
from core.converter import Converter
from utils.helpers import sanitize_name

class Organizer:
    """
    Lógica principal de organización de bibliotecas musicales.
    """

    def __init__(self, stop_event=None):
        self.stop_event = stop_event
        self.scanner = Scanner(stop_event)
        self.mb_client = MusicBrainzClient()

    def process_library(
        self, 
        source: str, 
        dest: str, 
        options: dict, 
        progress_callback: Callable
    ):
        """
        Escanea y procesa los archivos según las opciones seleccionadas.
        """
        files = self.scanner.scan_directory(source)
        total = len(files)
        
        stats = {
            'processed': 0,
            'converted': 0,
            'errors': 0,
            'skipped': 0
        }

        for i, file_path in enumerate(files):
            if self.stop_event and self.stop_event.is_set():
                break

            filename = os.path.basename(file_path)
            ext = os.path.splitext(filename)[1].lower()
            
            progress_callback(i + 1, total, f"Procesando: {filename}")

            try:
                # 1. Obtener tags
                tags = Tagger.get_tags(file_path)
                
                # 2. Enriquecer con MusicBrainz si se solicita
                if options.get('fetch_metadata') and (not tags['artist'] or not tags['album']):
                    # Intento de inferir desde el nombre de archivo si no hay tags
                    search_artist = tags['artist']
                    search_title = tags['title']
                    if not search_artist and " - " in filename:
                        parts = filename.split(" - ")
                        search_artist = parts[0]
                        search_title = parts[1].split(".")[0]
                    
                    if search_artist:
                        metadata = self.mb_client.search_metadata(search_artist, title=search_title)
                        if metadata:
                            for key in ['artist', 'album', 'year', 'genre', 'title']:
                                if key in metadata and not tags.get(key):
                                    tags[key] = metadata[key]
                            
                            # 3. Descargar cover si se solicita
                            if options.get('download_covers') and not tags['has_cover']:
                                cover = self.mb_client.get_cover_art(metadata.get('mbid'))
                                if cover:
                                    Tagger.save_tags(file_path, tags, cover)
                                    tags['has_cover'] = True
                                else:
                                    Tagger.save_tags(file_path, tags)
                            else:
                                Tagger.save_tags(file_path, tags)

                # 4. Conversión WAV -> FLAC
                current_file = file_path
                if ext == '.wav' and options.get('convert_wav'):
                    conv_dir = os.path.join(dest, "_converted")
                    flac_name = os.path.splitext(filename)[0] + ".flac"
                    flac_path = os.path.join(conv_dir, flac_name)
                    if Converter.wav_to_flac(file_path, flac_path, self.stop_event):
                        current_file = flac_path
                        ext = ".flac"
                        stats['converted'] += 1
                        # Copiar tags al nuevo FLAC
                        Tagger.save_tags(current_file, tags)

                # 5. Organizar en carpetas
                if options.get('organize_folders'):
                    artist = sanitize_name(tags['artist'] or "Unknown Artist")
                    album = sanitize_name(tags['album'] or "Unknown Album")
                    year = tags.get('year', '')
                    
                    target_dir = os.path.join(dest, artist)
                    if options.get('use_year_folders') and year:
                        target_dir = os.path.join(target_dir, f"{year} - {album}")
                    else:
                        target_dir = os.path.join(target_dir, album)
                    
                    os.makedirs(target_dir, exist_ok=True)
                    
                    final_path = os.path.join(target_dir, os.path.basename(current_file))
                    
                    # Manejar colisión de nombres
                    if os.path.exists(final_path):
                        base, ext_final = os.path.splitext(os.path.basename(current_file))
                        final_path = os.path.join(target_dir, f"{base}_1{ext_final}")

                    if options.get('move_files'):
                        shutil.move(current_file, final_path)
                    else:
                        shutil.copy2(current_file, final_path)
                
                stats['processed'] += 1

            except Exception as e:
                print(f"Error procesando {filename}: {e}")
                stats['errors'] += 1

        return stats
