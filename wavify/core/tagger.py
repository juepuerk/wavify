import os
from mutagen.id3 import ID3, TIT2, TPE1, TALB, TDRC, TCON, TRCK, APIC
from mutagen.flac import FLAC, Picture
from mutagen.oggvorbis import OggVorbis
from mutagen.mp4 import MP4, MP4Cover
from mutagen import File

class Tagger:
    """
    Clase para lectura y escritura de metadatos en archivos de audio.
    """

    @staticmethod
    def get_tags(file_path: str) -> dict:
        """
        Extrae tags básicos de un archivo.
        """
        tags = {
            'title': '',
            'artist': '',
            'album': '',
            'year': '',
            'genre': '',
            'track': '',
            'has_cover': False
        }
        
        try:
            audio = File(file_path)
            if audio is None:
                return tags

            ext = os.path.splitext(file_path)[1].lower()

            if ext == '.mp3':
                if audio.tags:
                    tags['title'] = str(audio.tags.get('TIT2', ''))
                    tags['artist'] = str(audio.tags.get('TPE1', ''))
                    tags['album'] = str(audio.tags.get('TALB', ''))
                    tags['year'] = str(audio.tags.get('TDRC', ''))
                    tags['genre'] = str(audio.tags.get('TCON', ''))
                    tags['track'] = str(audio.tags.get('TRCK', ''))
                    tags['has_cover'] = any(isinstance(frame, APIC) for frame in audio.tags.values())
            elif ext in ['.flac', '.ogg']:
                tags['title'] = audio.get('title', [''])[0]
                tags['artist'] = audio.get('artist', [''])[0]
                tags['album'] = audio.get('album', [''])[0]
                tags['year'] = audio.get('date', [''])[0]
                tags['genre'] = audio.get('genre', [''])[0]
                tags['track'] = audio.get('tracknumber', [''])[0]
                if ext == '.flac':
                    tags['has_cover'] = len(audio.pictures) > 0
            elif ext == '.m4a':
                tags['title'] = audio.get('\xa9nam', [''])[0]
                tags['artist'] = audio.get('\xa9ART', [''])[0]
                tags['album'] = audio.get('\xa9alb', [''])[0]
                tags['year'] = audio.get('\xa9day', [''])[0]
                tags['genre'] = audio.get('\xa9gen', [''])[0]
                tags['track'] = str(audio.get('trkn', [('', '')])[0][0])
                tags['has_cover'] = 'covr' in audio
        except Exception as e:
            print(f"Error leyendo tags de {file_path}: {e}")
            
        return tags

    @staticmethod
    def save_tags(file_path: str, data: dict, cover_bytes: bytes = None):
        """
        Guarda los tags y el cover art en el archivo.
        """
        ext = os.path.splitext(file_path)[1].lower()
        try:
            if ext == '.mp3':
                try:
                    audio = ID3(file_path)
                except:
                    audio = ID3()
                
                audio.add(TIT2(encoding=3, text=data.get('title', '')))
                audio.add(TPE1(encoding=3, text=data.get('artist', '')))
                audio.add(TALB(encoding=3, text=data.get('album', '')))
                audio.add(TDRC(encoding=3, text=data.get('year', '')))
                audio.add(TCON(encoding=3, text=data.get('genre', '')))
                audio.add(TRCK(encoding=3, text=data.get('track', '')))
                
                if cover_bytes:
                    audio.add(APIC(
                        encoding=3,
                        mime='image/jpeg',
                        type=3,
                        desc='Front cover',
                        data=cover_bytes
                    ))
                audio.save(file_path)

            elif ext == '.flac':
                audio = FLAC(file_path)
                audio['title'] = data.get('title', '')
                audio['artist'] = data.get('artist', '')
                audio['album'] = data.get('album', '')
                audio['date'] = data.get('year', '')
                audio['genre'] = data.get('genre', '')
                audio['tracknumber'] = data.get('track', '')
                
                if cover_bytes:
                    pic = Picture()
                    pic.type = 3
                    pic.mime = 'image/jpeg'
                    pic.desc = 'Front cover'
                    pic.data = cover_bytes
                    audio.clear_pictures()
                    audio.add_picture(pic)
                audio.save()

            elif ext == '.m4a':
                audio = MP4(file_path)
                audio['\xa9nam'] = [data.get('title', '')]
                audio['\xa9ART'] = [data.get('artist', '')]
                audio['\xa9alb'] = [data.get('album', '')]
                audio['\xa9day'] = [data.get('year', '')]
                audio['\xa9gen'] = [data.get('genre', '')]
                # trkn es una tupla (track, total)
                try:
                    tr = int(data.get('track', '0'))
                    audio['trkn'] = [(tr, 0)]
                except: pass
                
                if cover_bytes:
                    audio['covr'] = [MP4Cover(cover_bytes, imageformat=MP4Cover.FORMAT_JPEG)]
                audio.save()
        except Exception as e:
            print(f"Error guardando tags en {file_path}: {e}")
