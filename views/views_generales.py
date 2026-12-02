import tkinter as tk
from tkinter import Tk,Label,Entry,Button
from tkinter import messagebox
from tkinter import ttk

class ViewsGenerales():
    @staticmethod
    def agregar_placeholder(entry, placeholder, color="grey"):
        color_original = entry["fg"]
        entry.color_original = color_original  # Guardamos el color original en el widget
        entry.es_placeholder = True
        # Guardamos un atributo personalizado en el widget para saber su estado
        entry.es_placeholder = True 

        entry.insert(0, placeholder)
        entry.config(fg=color)

        def al_entrar(event):
            if entry.es_placeholder:
                entry.delete(0, tk.END)
                entry.config(fg=color_original)
                entry.es_placeholder = False

        def al_salir(event):
            if not entry.get():
                entry.insert(0, placeholder)
                entry.config(fg=color)
                entry.es_placeholder = True
        entry.bind("<FocusIn>", al_entrar)
        entry.bind("<FocusOut>", al_salir)
    @staticmethod
    def establecer_valor(entry, valor):
        entry.delete(0, "end")
        if valor:  
            entry.insert(0, valor)
            entry.es_placeholder = False
            if hasattr(entry, "color_original"):
                entry.config(fg=entry.color_original)
        else:
            entry.event_generate("<FocusOut>")
    @staticmethod
    def mensaje_error_numeros_numericos():
        messagebox.showerror(title='ERROR', message="HAY CAMPOS QUE DEBEN SER NUMERICOS... INTENTE DE NUEVO")
    
    def borrarPantalla(self):
        for widget in self.ventana.winfo_children():
            widget.destroy()
    @staticmethod    
    def respuesta_sql(respuesta):
        if respuesta:
            messagebox.showinfo(title="::EXITO::", message="Accion como yo ...exitosa")
        else:
            messagebox.showerror(title='VERIFIQUE ', message="Esta accion no pudo realizarse con exito")
