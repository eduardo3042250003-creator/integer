from tkinter import * 
from tkinter import messagebox
import tkinter as tk
from tkinter import ttk 
from clientes import clientesbd
from tkcalendar import DateEntry
from controllers import controllers_generales
from trabajadores import trabajadoresbd
from views.views_generales import ViewsGenerales

class TrabajadoresMVC():
    def __init__(self, ventana, funcionMenu):
        self.ventana = ventana
        self.crearMenuSuperior = funcionMenu
        self.ventana.geometry("800x600")
        self.mostrarTrabajadoresView()
    def mostrarTrabajadoresView(self):
        ViewsGenerales.borrarPantalla(self)
        contenedor = tk.Frame(self.ventana)
        contenedor.pack(fill="both", expand=True)
        self.crearMenuSuperior(contenedor)
        Label(contenedor, text="trabajadores").pack(anchor="w", padx=10, pady=5)
        frame_tabla = tk.Frame(contenedor)
        frame_tabla.pack(fill="both", expand=True, padx=10, pady=5)
        columnas = ("id", "nombre", "apellido P", "apellido M", "username", "password","puesto", "telefono ", "email", "Estatus","fechaRegistro")
        tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings")
        datos = self.mostrarTrabajadoresController()
        for col in columnas:
            tabla.heading(col, text=col)
            tabla.column(col, width=80)
        if datos:
            for trabajador in datos:
                tabla.insert("", tk.END, values=trabajador)
        tabla.pack(side="top", fill="both", expand=True)
        tabla.bind("<<TreeviewSelect>>", self.alSeleccionar) 
        frame_botones = tk.Frame(contenedor)
        frame_botones.pack(fill="x", padx=10, pady=10)
        Button(frame_botones, text="agregar", command=self.agregarTrabajadoresView).pack(side="right", padx=5)
        self.ButtonEditar = Button(frame_botones, text="Editar", command=self.editarTrabajadoresView)
        self.ButtonEditar.pack(side="right", padx=5)
        self.ButtonEditar.config(state=tk.DISABLED)
    def alSeleccionar(self,event):
        seleccion = event.widget.selection()
        if seleccion:
            valores = event.widget.item(seleccion[0], "values")
            self.id_seleccionado = valores[0]
            self.ButtonEditar.config(state="normal")
