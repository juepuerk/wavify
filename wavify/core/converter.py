import os
import soundfile as sf
import numpy as np

class Converter:
    """
    Clase para convertir archivos WAV a FLAC.
    """

    @staticmethod
    def wav_to_flac(wav_path: str, flac_path: str, stop_event=None) -> bool:
        """
        Convierte un archivo WAV a FLAC manteniendo la calidad.
        """
        try:
            # Asegurar que el directorio de destino existe
            os.makedirs(os.path.dirname(flac_path), exist_ok=True)

            # Intentar leer el WAV
            # Usamos float32 como fallback para manejar 24/32 bits
            try:
                data, samplerate = sf.read(wav_path, dtype='int16')
                subtype = 'PCM_16'
            except:
                data, samplerate = sf.read(wav_path, dtype='float32')
                subtype = 'PCM_24'

            if stop_event and stop_event.is_set():
                return False

            # Escribir FLAC
            sf.write(flac_path, data, samplerate, format='FLAC', subtype=subtype)
            return True
        except Exception as e:
            print(f"Error convirtiendo {wav_path}: {e}")
            return False
