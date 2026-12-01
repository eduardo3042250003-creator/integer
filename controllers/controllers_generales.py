import tkinter as tk
from tkinter import Tk,Label,Entry,Button
from tkinter import messagebox
from tkinter import ttk

class ControllersGenerales:
    @staticmethod
    def verificar_campos_vacios_view(campos):
        campos_validos = ControllersGenerales.verificar_campos_vacios(campos)
        if campos_validos == False:
            messagebox.showerror(title='ERROR', message="HAY CAMPOS VACIOS... INTENTE DE NUEVO")
        return campos_validos
            
    ##controladores
    @staticmethod
    def verificar_campos_vacios(campos):
        if any(getattr(campo, "es_placeholder", False) or not campo.get().strip() for campo in campos):
            return False
        else:
            return True
    @staticmethod
    def verificar_campos_numericos(camposNumericos):
        try:
            for campo in camposNumericos:
                campo=int(campo)
            return True
        except ValueError:
            return False

    