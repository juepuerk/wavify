import requests
import time
from typing import Optional, Dict

class MusicBrainzClient:
    """
    Cliente para interactuar con la API de MusicBrainz y Cover Art Archive.
    """
    BASE_URL = "https://musicbrainz.org/ws/2"
    COVER_URL = "https://coverartarchive.org/release/{mbid}/front-250"
    USER_AGENT = "Wavify/1.0 (wavify-app@patologico.co)"
    
    def __init__(self):
        self._cover_cache: Dict[str, bytes] = {}

    def _get(self, endpoint: str, params: dict) -> Optional[dict]:
        """
        Realiza una petición GET respetando el rate limit.
        """
        params['fmt'] = 'json'
        headers = {'User-Agent': self.USER_AGENT}
        try:
            # Respetar rate limit de 1 req/sec
            time.sleep(1)
            response = requests.get(f"{self.BASE_URL}/{endpoint}", params=params, headers=headers, timeout=10)
            if response.status_code == 200:
                return response.json()
        except Exception as e:
            print(f"Error MusicBrainz: {e}")
        return None

    def search_metadata(self, artist: str, album: str = "", title: str = "") -> Optional[dict]:
        """
        Busca información de una canción o álbum.
        """
        if album:
            query = f'release:"{album}" AND artist:"{artist}"'
            result = self._get("release", {"query": query})
            if result and result.get('releases'):
                rel = result['releases'][0]
                return {
                    'mbid': rel['id'],
                    'album': rel['title'],
                    'artist': rel.get('artist-credit', [{}])[0].get('name', artist),
                    'year': rel.get('date', '')[:4],
                    'genre': rel.get('genres', [{}])[0].get('name', '') if rel.get('genres') else ''
                }
        elif title:
            query = f'recording:"{title}" AND artist:"{artist}"'
            result = self._get("recording", {"query": query})
            if result and result.get('recordings'):
                rec = result['recordings'][0]
                rel = rec.get('releases', [{}])[0]
                return {
                    'mbid': rel.get('id', ''),
                    'title': rec['title'],
                    'artist': rec.get('artist-credit', [{}])[0].get('name', artist),
                    'album': rel.get('title', ''),
                    'year': rel.get('date', '')[:4]
                }
        return None

    def get_cover_art(self, mbid: str) -> Optional[bytes]:
        """
        Obtiene la carátula desde Cover Art Archive con cache en memoria.
        """
        if not mbid:
            return None
            
        if mbid in self._cover_cache:
            return self._cover_cache[mbid]

        try:
            url = self.COVER_URL.format(mbid=mbid)
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                self._cover_cache[mbid] = response.content
                return response.content
        except Exception as e:
            print(f"Error Cover Art Archive: {e}")
        return None
