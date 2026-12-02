import customtkinter as ctk
from CTkMessagebox import CTkMessagebox
from CTkFileDialog import askdirectory

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Paleta
COLOR_FONDO = "#0f1117"
COLOR_TARJETA = "#181b23"
COLOR_ELEMENTO = "#222632"
COLOR_BORDE = "#2c3140"
COLOR_ACENTO = "#6c5ce7"
COLOR_ACENTO_HOVER = "#5a4bd1"
COLOR_EXITO = "#00b894"
COLOR_EXITO_HOVER = "#019875"
COLOR_PELIGRO = "#e5484d"
COLOR_PELIGRO_HOVER = "#c93a3f"
COLOR_NEUTRO = "#2c3140"
COLOR_NEUTRO_HOVER = "#394058"
COLOR_TEXTO = "#e8eaf0"
COLOR_TEXTO_SUAVE = "#8b91a3"


class UsuarioView(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Convertidor MP3")
        self.geometry("980x640")
        self.minsize(860, 560)
        self.configure(fg_color=COLOR_FONDO)

        self.fuente_titulo = ctk.CTkFont(family="Segoe UI", size=22, weight="bold")
        self.fuente_seccion = ctk.CTkFont(family="Segoe UI", size=15, weight="bold")
        self.fuente_normal = ctk.CTkFont(family="Segoe UI", size=13)
        self.fuente_pequena = ctk.CTkFont(family="Segoe UI", size=11)

        self.rowconfigure(1, weight=1)
        self.columnconfigure(0, weight=5, uniform="cols")
        self.columnconfigure(1, weight=4, uniform="cols")
        self.configurar_paneles()

    # helpers
    def _tarjeta(self, parent):
        return ctk.CTkFrame(parent, fg_color=COLOR_TARJETA, corner_radius=16,  border_width=1, border_color=COLOR_BORDE, )

    def _entrada(self, parent, placeholder, **kwargs):
        return ctk.CTkEntry( parent, placeholder_text=placeholder, height=38, corner_radius=10, fg_color=COLOR_ELEMENTO, border_color=COLOR_BORDE, border_width=1,text_color=COLOR_TEXTO, placeholder_text_color=COLOR_TEXTO_SUAVE,font=self.fuente_normal, **kwargs,)

    def _boton(self, parent, texto, color=COLOR_ACENTO, hover=COLOR_ACENTO_HOVER, **kwargs):
        kwargs.setdefault("height", 38)
        kwargs.setdefault("font", self.fuente_normal)
        return ctk.CTkButton(  parent, text=texto, corner_radius=10, fg_color=color, hover_color=hover, text_color="#ffffff", **kwargs,  )

    def _etiqueta_seccion(self, parent, texto):
        return ctk.CTkLabel(parent, text=texto, font=self.fuente_seccion, text_color=COLOR_TEXTO, anchor="w")

    # layout
    def configurar_paneles(self):
        self.configurar_encabezado()
        self.configurar_panel_canciones()
        self.configurar_panel_controles()

    def configurar_encabezado(self):
        encabezado = ctk.CTkFrame(self, fg_color="transparent")
        encabezado.grid(row=0, column=0, columnspan=2, sticky="ew", padx=24, pady=(20, 4))
        encabezado.columnconfigure(1, weight=1)

        icono = ctk.CTkLabel( encabezado, text="♪", width=44, height=44, corner_radius=12,  fg_color=COLOR_ACENTO, text_color="#ffffff",  font=ctk.CTkFont(size=22, weight="bold"),  )
        icono.grid(row=0, column=0, rowspan=2, padx=(0, 14))

        ctk.CTkLabel(  encabezado, text="Convertidor MP3", font=self.fuente_titulo,text_color=COLOR_TEXTO, anchor="w").grid(row=0, column=1, sticky="w")
        ctk.CTkLabel(encabezado, text="Descarga audio desde una URL y conviértelo a MP3", font=self.fuente_pequena, text_color=COLOR_TEXTO_SUAVE, anchor="w",).grid(row=1, column=1, sticky="w")

    def configurar_panel_canciones(self):
        self.panel_canciones = self._tarjeta(self)
        self.panel_canciones.grid(row=1, column=0, sticky="nsew", padx=(24, 10), pady=16)
        self.panel_canciones.rowconfigure(1, weight=1)
        self.panel_canciones.columnconfigure(0, weight=1)

        cabecera = ctk.CTkFrame(self.panel_canciones, fg_color="transparent")
        cabecera.grid(row=0, column=0, sticky="ew", padx=20, pady=(18, 8))
        cabecera.columnconfigure(0, weight=1)
        self._etiqueta_seccion(cabecera, "Lista de canciones").grid(row=0, column=0, sticky="w")
        self.etiqueta_contador = ctk.CTkLabel( cabecera, text="0 / 10", width=60, height=24, corner_radius=12,
            fg_color=COLOR_ELEMENTO, text_color=COLOR_TEXTO_SUAVE, font=self.fuente_pequena)
        self.etiqueta_contador.grid(row=0, column=1, sticky="e")

        self.lista_canciones = ctk.CTkScrollableFrame(self.panel_canciones, fg_color="transparent", scrollbar_button_color=COLOR_NEUTRO, scrollbar_button_hover_color=COLOR_NEUTRO_HOVER,  )
        self.lista_canciones.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 12))
        self.lista_canciones.columnconfigure(0, weight=1)
        self._mostrar_lista_vacia()

    def configurar_panel_controles(self):
        self.panel_controles = ctk.CTkScrollableFrame( self, fg_color="transparent",  scrollbar_button_color=COLOR_NEUTRO, scrollbar_button_hover_color=COLOR_NEUTRO_HOVER, )
        self.panel_controles.grid(row=1, column=1, sticky="nsew", padx=(10, 14), pady=16)
        self.panel_controles.columnconfigure(0, weight=1)

        # Agregar
        tarjeta = self._tarjeta(self.panel_controles)
        tarjeta.grid(row=0, column=0, sticky="ew", pady=(0, 12))
        tarjeta.columnconfigure(0, weight=1)
        self._etiqueta_seccion(tarjeta, "Agregar canción").grid(row=0, column=0, columnspan=2, sticky="w", padx=18, pady=(16, 8))
        self.entrada_agregar_cancion = self._entrada(tarjeta, "https://...")
        self.entrada_agregar_cancion.grid(row=1, column=0, sticky="ew", padx=(18, 8), pady=(0, 16))
        self.boton_guardar = self._boton(tarjeta, "Agregar", width=90)
        self.boton_guardar.grid(row=1, column=1, padx=(0, 18), pady=(0, 16))

        # Editar
        tarjeta = self._tarjeta(self.panel_controles)
        tarjeta.grid(row=1, column=0, sticky="ew", pady=(0, 12))
        tarjeta.columnconfigure(1, weight=1)
        self._etiqueta_seccion(tarjeta, "Editar lista").grid(row=0, column=0, columnspan=3, sticky="w", padx=18, pady=(16, 8))

        self.entrada_eliminar_cancion = self._entrada(tarjeta, "Índice", width=80)
        self.entrada_eliminar_cancion.grid(row=1, column=0, sticky="w", padx=(18, 8), pady=(0, 10))
        self.boton_eliminar = self._boton(tarjeta, "Eliminar", COLOR_PELIGRO, COLOR_PELIGRO_HOVER)
        self.boton_eliminar.grid(row=1, column=1, columnspan=2, sticky="ew", padx=(0, 18), pady=(0, 10))

        self.entrada_modificar_cancion = self._entrada(tarjeta, "Índice", width=80)
        self.entrada_modificar_cancion.grid(row=2, column=0, sticky="w", padx=(18, 8), pady=(0, 10))
        self.entrada_nueva_cancion = self._entrada(tarjeta, "Nueva URL")
        self.entrada_nueva_cancion.grid(row=2, column=1, columnspan=2, sticky="ew", padx=(0, 18), pady=(0, 10))
        self.boton_modificar = self._boton(tarjeta, "Modificar", COLOR_NEUTRO, COLOR_NEUTRO_HOVER)
        self.boton_modificar.grid(row=3, column=0, columnspan=3, sticky="ew", padx=18, pady=(0, 16))

        # Carpeta
        tarjeta = self._tarjeta(self.panel_controles)
        tarjeta.grid(row=2, column=0, sticky="ew", pady=(0, 12))
        tarjeta.columnconfigure(0, weight=1)
        self._etiqueta_seccion(tarjeta, "Carpeta de descarga").grid(row=0, column=0, columnspan=2, sticky="w", padx=18, pady=(16, 8))
        self.ruta_carpeta_descarga = self._entrada(tarjeta, "Selecciona la carpeta de descarga", state="readonly", )
        self.ruta_carpeta_descarga.grid(row=1, column=0, sticky="ew", padx=(18, 8), pady=(0, 16))
        self.boton_seleccionar_carpeta = self._boton( tarjeta, "Examinar", COLOR_NEUTRO, COLOR_NEUTRO_HOVER, width=90, command=self.seleccionar_carpeta,  )
        self.boton_seleccionar_carpeta.grid(row=1, column=1, padx=(0, 18), pady=(0, 16))

        # Acciones
        self.boton_descargar = self._boton(self.panel_controles, "⬇  Descargar canciones", COLOR_EXITO, COLOR_EXITO_HOVER,height=46, font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"), )
        self.boton_descargar.grid(row=3, column=0, sticky="ew", pady=(0, 8))

        self.boton_eliminar_todas = ctk.CTkButton(self.panel_controles, text="Eliminar todas las canciones", height=38, corner_radius=10, fg_color="transparent", border_width=1, border_color=COLOR_PELIGRO, text_color=COLOR_PELIGRO, hover_color="#2a1a1d", font=self.fuente_normal )
        self.boton_eliminar_todas.grid(row=4, column=0, sticky="ew")

        # Progreso
        self.etiqueta_estado = ctk.CTkLabel( self.panel_controles, text="", font=self.fuente_pequena,text_color=COLOR_TEXTO_SUAVE, anchor="w", wraplength=330, justify="left", )
        self.barra_progreso = ctk.CTkProgressBar( self.panel_controles, height=8, progress_color=COLOR_EXITO, fg_color=COLOR_ELEMENTO,  )
        self.barra_progreso.set(0)

    # avisos
    def aviso_descarga_exitosa(self):
        CTkMessagebox(title="Descarga exitosa", message="Todas las canciones se han descargado correctamente.",icon="check")

    def aviso_descarga_fallida(self, mensaje_error):
        CTkMessagebox(title="Error de descarga", message=mensaje_error, icon="cancel")

    def aviso_precaucion(self, mensaje_precaucion):
        CTkMessagebox(title="Precaución", message=mensaje_precaucion, icon="warning")

    # lista
    def _mostrar_lista_vacia(self):
        self.etiqueta_vacia = ctk.CTkLabel(  self.lista_canciones, text="Aún no hay canciones.\nAgrega una URL para comenzar.",font=self.fuente_normal, text_color=COLOR_TEXTO_SUAVE, justify="center",  )
        self.etiqueta_vacia.grid(row=0, column=0, pady=60)

    def limpiar_lista(self):
        for widget in self.lista_canciones.winfo_children(): widget.destroy()
        self._total_canciones = 0
        self.etiqueta_contador.configure(text="0 / 10")

    def anadir_cancion_a_lista(self, cancion: str):
        indice, _, url = cancion.partition(": ")
        if not hasattr(self, "_total_canciones"):
            self._total_canciones = 0
        if self._total_canciones == 0:
            for widget in self.lista_canciones.winfo_children():
                widget.destroy()

        fila = ctk.CTkFrame(self.lista_canciones, fg_color=COLOR_ELEMENTO, corner_radius=10)
        fila.grid(row=self._total_canciones, column=0, sticky="ew", padx=6, pady=4)
        fila.columnconfigure(1, weight=1)

        ctk.CTkLabel(fila, text=indice, width=30, height=30, corner_radius=8,fg_color=COLOR_ACENTO, text_color="#ffffff", font=self.fuente_pequena, ).grid(row=0, column=0, padx=(10, 10), pady=10)
        ctk.CTkLabel( fila, text=url, anchor="w", justify="left", wraplength=340, font=self.fuente_normal, text_color=COLOR_TEXTO,  ).grid(row=0, column=1, sticky="ew", padx=(0, 12), pady=10)

        self._total_canciones += 1
        self.etiqueta_contador.configure(text=f"{self._total_canciones} / 10")

    # progreso
    def establecer_descargando(self, activo: bool):
        estado = "disabled" if activo else "normal"
        for boton in (
            self.boton_guardar, self.boton_eliminar, self.boton_modificar,
            self.boton_seleccionar_carpeta, self.boton_descargar, self.boton_eliminar_todas, ):
            boton.configure(state=estado)
        if activo:
            self.barra_progreso.set(0)
            self.etiqueta_estado.configure(text="Preparando descarga...")
            self.etiqueta_estado.grid(row=5, column=0, sticky="ew", pady=(14, 4))
            self.barra_progreso.grid(row=6, column=0, sticky="ew")
        else:
            self.etiqueta_estado.grid_remove()
            self.barra_progreso.grid_remove()

    def actualizar_progreso(self, actual: int, total: int, url: str):
        self.barra_progreso.set((actual - 1) / total)
        self.etiqueta_estado.configure(text=f"Descargando {actual} de {total}\n{url}")

    # carpeta
    def mostrar_ruta_carpeta(self, ruta):
        self.ruta_carpeta_descarga.configure(state="normal")
        self.ruta_carpeta_descarga.delete(0, "end")
        self.ruta_carpeta_descarga.insert(0, str(ruta))
        self.ruta_carpeta_descarga.configure(state="readonly")

    def seleccionar_carpeta(self):
        ruta = askdirectory()
        if ruta:
            self.mostrar_ruta_carpeta(ruta)
