import queue
import threading


class UsuarioController:
    def __init__(self, model, view):
        self.model = model
        self.view = view
        self.cola = queue.Queue()
        self.descargando = False
        self.conectar_eventos()
        self.asignar_ruta_carpeta_descarga()

    def conectar_eventos(self):
        self.view.boton_guardar.configure(command=self.agregar_cancion)
        self.view.boton_eliminar.configure(command=self.eliminar_cancion)
        self.view.boton_modificar.configure(command=self.modificar_cancion)
        self.view.boton_seleccionar_carpeta.configure(command=self.seleccionar_carpeta)
        self.view.boton_descargar.configure(command=self.descargar_canciones)
        self.view.boton_eliminar_todas.configure(command=self.eliminar_todas_canciones)

    def asignar_ruta_carpeta_descarga(self):
        self.view.mostrar_ruta_carpeta(self.model.ruta_carpeta_descargas)

    def _bloqueado(self) -> bool:
        if self.descargando:
            self.view.aviso_precaucion("Hay una descarga en curso. Espera a que termine.")
        return self.descargando

    def agregar_cancion(self):
        if self._bloqueado():
            return
        try:
            self.model.agregar_cancion(self.view.entrada_agregar_cancion.get())
        except ValueError as e:
            self.view.aviso_precaucion(str(e))
            return
        self.view.entrada_agregar_cancion.delete(0, "end")
        self.actualizar_lista_canciones()

    def _leer_indice(self, texto: str) -> int:
        try:
            return int(texto.strip())
        except ValueError:
            raise ValueError("Por favor, ingresa un índice numérico.")

    def eliminar_cancion(self):
        if self._bloqueado():
            return
        try:
            indice = self._leer_indice(self.view.entrada_eliminar_cancion.get())
            self.model.remover_cancion(indice)
        except (ValueError, IndexError) as e:
            self.view.aviso_precaucion(str(e))
            return
        self.view.entrada_eliminar_cancion.delete(0, "end")
        self.actualizar_lista_canciones()

    def eliminar_todas_canciones(self):
        if self._bloqueado():
            return
        self.model.eliminar_todas_canciones()
        self.actualizar_lista_canciones()

    def modificar_cancion(self):
        if self._bloqueado():
            return
        try:
            indice = self._leer_indice(self.view.entrada_modificar_cancion.get())
            self.model.modificar_cancion(indice, self.view.entrada_nueva_cancion.get())
        except (ValueError, IndexError) as e:
            self.view.aviso_precaucion(str(e))
            return
        self.view.entrada_modificar_cancion.delete(0, "end")
        self.view.entrada_nueva_cancion.delete(0, "end")
        self.actualizar_lista_canciones()

    def seleccionar_carpeta(self):
        if self._bloqueado():
            return
        anterior = self.view.ruta_carpeta_descarga.get()
        self.view.seleccionar_carpeta()
        nueva = self.view.ruta_carpeta_descarga.get()
        if nueva == anterior:
            return
        error = self.model.verificar_carpeta(nueva)
        if error:
            self.view.mostrar_ruta_carpeta(anterior)
            self.view.aviso_precaucion(error)
            return
        self.model.ruta_carpeta_descargas = nueva

    def actualizar_lista_canciones(self):
        self.view.limpiar_lista()
        if not self.model.lista_descargas:
            self.view._mostrar_lista_vacia()
        for indice, cancion in enumerate(self.model.lista_descargas):
            self.view.anadir_cancion_a_lista(f"{indice}: {cancion}")

    def descargar_canciones(self):
        if self._bloqueado():
            return
        if not self.model.lista_descargas:
            self.view.aviso_precaucion("No hay canciones en la lista para descargar.")
            return
        carpeta = self.view.ruta_carpeta_descarga.get()
        error = self.model.verificar_carpeta(carpeta) or self.model.verificar_ffmpeg()
        if error:
            self.view.aviso_precaucion(error)
            return

        self.descargando = True
        self.view.establecer_descargando(True)
        hilo = threading.Thread(target=self._trabajo_descarga, args=(carpeta,), daemon=True)
        hilo.start()
        self.view.after(100, self._revisar_cola)

    def _trabajo_descarga(self, carpeta):
        def progreso(actual, total, url):
            self.cola.put(("progreso", actual, total, url))

        resultado = self.model.descargar_canciones(carpeta, progreso)
        self.cola.put(("fin", resultado))

    def _revisar_cola(self):
        terminado = False
        while True:
            try:
                mensaje = self.cola.get_nowait()
            except queue.Empty:
                break
            if mensaje[0] == "progreso":
                _, actual, total, url = mensaje
                self.view.actualizar_progreso(actual, total, url)
            else:
                terminado = True
                self._finalizar_descarga(mensaje[1])
        if not terminado:
            self.view.after(100, self._revisar_cola)

    def _finalizar_descarga(self, resultado):
        self.descargando = False
        self.view.establecer_descargando(False)
        self.actualizar_lista_canciones()
        if resultado == "Exito":
            self.view.aviso_descarga_exitosa()
        else:
            self.view.aviso_descarga_fallida(resultado)
