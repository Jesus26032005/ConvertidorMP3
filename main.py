import customtkinter as ctk
from model import UsuarioModel
from view import UsuarioView
from controller import UsuarioController

if __name__ == "__main__":
    ctk.set_appearance_mode("Dark")
    ctk.set_default_color_theme("blue")

    modelo = UsuarioModel()
    vista = UsuarioView()
    controlador = UsuarioController(modelo, vista)

    vista.mainloop()