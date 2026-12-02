import os
import shutil
from pathlib import Path
from urllib.parse import urlparse

import yt_dlp
from yt_dlp.utils import DownloadError, PostProcessingError

MAX_CANCIONES = 10


class UsuarioModel:
    def __init__(self):
        self.lista_descargas = []
        self.ruta_carpeta_descargas = Path(__file__).parent

    # Validaciones
    @staticmethod
    def validar_url(url: str) -> str:
        url = (url or "").strip()
        if not url:
            raise ValueError("Por favor, ingresa una URL.")
        partes = urlparse(url)
        if partes.scheme not in ("http", "https") or not partes.netloc:
            raise ValueError("La URL debe empezar por http:// o https:// y ser válida.")
        return url

    def validar_indice(self, indice: int) -> None:
        if not self.lista_descargas:
            raise IndexError("La lista está vacía.")
        if indice < 0 or indice >= len(self.lista_descargas):
            raise IndexError(f"El índice debe estar entre 0 y {len(self.lista_descargas) - 1}.")

    def verificar_carpeta(self, carpeta: str):
        if not carpeta:
            return "Selecciona una carpeta de descarga."
        ruta = Path(carpeta)
        if not ruta.exists():
            return f"La carpeta '{carpeta}' no existe. Por favor, selecciona una carpeta válida."
        if not ruta.is_dir():
            return f"'{carpeta}' no es una carpeta."
        if not os.access(ruta, os.W_OK):
            return f"No tienes permiso de escritura en '{carpeta}'."
        return None

    @staticmethod
    def verificar_ffmpeg():
        if shutil.which("ffmpeg") is None:
            return "FFmpeg no está instalado o no se encuentra en el PATH. Es necesario para convertir a MP3."
        return None

    # Lista
    def agregar_cancion(self, cancion: str) -> None:
        if len(self.lista_descargas) >= MAX_CANCIONES:
            raise ValueError(f"No puedes agregar más de {MAX_CANCIONES} canciones a la lista.")
        cancion = self.validar_url(cancion)
        if cancion in self.lista_descargas:
            raise ValueError("Esa URL ya está en la lista.")
        self.lista_descargas.append(cancion)

    def remover_cancion(self, indice_cancion: int) -> None:
        self.validar_indice(indice_cancion)
        self.lista_descargas.pop(indice_cancion)

    def eliminar_todas_canciones(self) -> None:
        self.lista_descargas.clear()

    def modificar_cancion(self, indice_cancion: int, nueva_cancion: str) -> None:
        self.validar_indice(indice_cancion)
        nueva_cancion = self.validar_url(nueva_cancion)
        if nueva_cancion in self.lista_descargas and self.lista_descargas[indice_cancion] != nueva_cancion:
            raise ValueError("Esa URL ya está en la lista.")
        self.lista_descargas[indice_cancion] = nueva_cancion

    # Descarga
    def descargar_canciones(self, carpeta_salida=None, progreso=None) -> str:
        if not self.lista_descargas:
            return "No hay canciones en la lista para descargar."

        carpeta_salida = str(carpeta_salida or self.ruta_carpeta_descargas)
        error = self.verificar_carpeta(carpeta_salida) or self.verificar_ffmpeg()
        if error:
            return error

        pendientes = list(self.lista_descargas)
        fallos = []
        for numero, cancion in enumerate(pendientes, start=1):
            if progreso:
                progreso(numero, len(pendientes), cancion)
            resultado = self.descargar_mp3(cancion, carpeta_salida)
            if resultado == "Exito":
                if cancion in self.lista_descargas:
                    self.lista_descargas.remove(cancion)
            else:
                fallos.append(f"{cancion}\n{resultado}")

        if fallos:
            return f"No se pudieron descargar {len(fallos)} de {len(pendientes)} canciones:\n\n" + "\n\n".join(fallos)
        return "Exito"

    def descargar_mp3(self, url: str, carpeta_salida: str):
        opciones = {
            "format": "bestaudio/best",
            "outtmpl": f"{carpeta_salida}/%(title)s.%(ext)s",
            "noplaylist": True,
            "quiet": True,
            "no_warnings": True,
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }],
        }
        try:
            with yt_dlp.YoutubeDL(opciones) as ydl:
                ydl.download([url])
            return "Exito"
        except DownloadError as e:
            return f"Error al descargar (URL inválida o no disponible): {e}"
        except PostProcessingError as e:
            return f"Error al convertir a MP3 (verifica que FFmpeg esté instalado): {e}"
        except Exception as e:
            return f"Ocurrió un error inesperado: {e}"
