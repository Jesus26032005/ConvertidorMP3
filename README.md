# Convertidor MP3

Aplicación de escritorio para descargar audio desde una URL (por ejemplo YouTube) y convertirlo a MP3. Hecha en Python con [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) y [yt-dlp](https://github.com/yt-dlp/yt-dlp), siguiendo el patrón MVC.

## Características

- Lista de hasta 10 canciones por tanda.
- Agregar, modificar y eliminar canciones por índice, o vaciar la lista completa.
- Elección de la carpeta de descarga (por defecto, la carpeta del proyecto).
- Descarga en segundo plano con barra de progreso, sin congelar la ventana.
- Validaciones: URL (`http`/`https`, sin duplicados), índices, carpeta y FFmpeg.
- Si una canción falla, las demás se siguen descargando y al final se muestra un resumen de los errores.
- Interfaz oscura y moderna.

## Requisitos

- Python 3.10 o superior
- [FFmpeg](https://ffmpeg.org/) instalado y disponible en el `PATH` (necesario para convertir a MP3)
- Tkinter (viene con Python; en algunas distribuciones se instala aparte)

### Instalar FFmpeg

| Sistema          | Comando                     |
| ---------------- | --------------------------- |
| Arch / CachyOS   | `sudo pacman -S ffmpeg`   |
| Debian / Ubuntu  | `sudo apt install ffmpeg` |
| Fedora           | `sudo dnf install ffmpeg` |
| macOS (Homebrew) | `brew install ffmpeg`     |
| Windows          | `winget install ffmpeg`   |

Comprueba la instalación con `ffmpeg -version`.

## Instalación

```bash
git clone <url-del-repositorio>
cd ConvertidorMP3

python -m venv venv
source venv/bin/activate        # Linux / macOS
# venv\Scripts\activate         # Windows

pip install -r requirements.txt
pip install CTkMessagebox CTkFileDialog
```

> `CTkMessagebox` y `CTkFileDialog` los importa `view.py`, pero todavía no están en `requirements.txt`.

## Uso

```bash
python main.py
```

1. Pega la URL en **Agregar canción** y pulsa **Agregar**.
2. Repite hasta tener las canciones que quieras (máximo 10).
3. Elige la carpeta con **Examinar**, o deja la que aparece por defecto.
4. Pulsa **Descargar canciones**.

Para editar la lista usa el número de índice que aparece junto a cada canción (empieza en 0).

## Estructura

```
ConvertidorMP3/
├── main.py          # Punto de entrada: crea modelo, vista y controlador
├── model.py         # Lista de canciones, validaciones y descarga con yt-dlp
├── view.py          # Interfaz gráfica (CustomTkinter)
├── controller.py    # Conecta vista y modelo; lanza la descarga en un hilo
└── requirements.txt
```

## Problemas comunes

- **"FFmpeg no está instalado..."**: instala FFmpeg (ver arriba) y reinicia la terminal.
- **"La URL debe empezar por http:// o https://"**: la URL debe incluir el protocolo.
- **Una canción falla pero las otras no**: se queda en la lista; revisa el mensaje de error del resumen.
- **No se ve la ventana en Linux**: comprueba que Tkinter esté instalado (`python -m tkinter`).

## Pendiente

- Incluir FFmpeg automáticamente para el usuario final (por ejemplo con `imageio-ffmpeg`).
- Progreso por porcentaje dentro de cada canción.
- Botón para cancelar la descarga.
- Empaquetar como aplicación.
