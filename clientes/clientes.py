from tkinter import * 
from tkinter import messagebox
import tkinter as tk
from tkinter import ttk 
from clientes import clientesbd
from tkcalendar import DateEntry

from estilos import crear_boton_redondeado, estilizar_boton_accion, estilizar_tabla, obtener_colores, estilizar_entry

class ClientesMVC:
    def __init__(self, ventana, funcionMenu):
        colores = obtener_colores()
        self.ventana = ventana
        self.crearMenuSuperior = funcionMenu
        self.ventana.geometry("800x600")
        self.ventana.configure(bg=colores["fondo_principal"])
        self.mostrarClientesView()

    def borrarPantalla(self):
        for widget in self.ventana.winfo_children():
            widget.destroy()

    def ejecutarTodoIns(self):
        self.agregarClientesController()
        self.borrarPantalla()
        self.mostrarClientesView()

    def ejecutarTodoAct(self):
        respuesta = messagebox.askyesno("advertencia", "seguro que deseas actualizar?")
        if respuesta:
            self.editarClientesController()
            self.borrarPantalla()
            self.mostrarClientesView()
        else:
            self.borrarPantalla()
            self.editarClientesView()
    def ejecutarTodobor(self):
        respuesta = messagebox.askyesno("advertencia", "seguro que deseas actualizar?")
        if respuesta:
            self.borrarClientesController()
            self.borrarPantalla()
            self.mostrarClientesView()
        else:
            self.borrarPantalla()
            self.editarClientesView()

    def mostrarClientesView(self):
        colores = obtener_colores()
        self.borrarPantalla()
        self.ventana.configure(bg=colores["fondo_principal"])

        contenedor = tk.Frame(self.ventana, bg=colores["fondo_principal"])
        contenedor.pack(fill="both", expand=True)
        self.crearMenuSuperior(contenedor)

        Label(contenedor, text="CLIENTES", font=("Arial", 14, "bold"), bg=colores["fondo_principal"], fg=colores["primario"]).pack(anchor="w", padx=12, pady=(10, 4))

        frame_tabla = tk.Frame(contenedor, bg=colores["fondo_campo"], highlightbackground=colores["borde_campo"], highlightthickness=1)
        frame_tabla.pack(fill="both", expand=True, padx=12, pady=6)

        columnas = ("id", "nombre", "telefono", "email", "calle", "numero", "colonia", "RFC", "registro", "Estatus")
        tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings")
        estilizar_tabla(tabla)

        datos = self.mostrarClientesController()

        for col in columnas:
            tabla.heading(col, text=col.upper())
            tabla.column(col, width=85, anchor="center")

        if datos:
            for idx, cliente in enumerate(datos):
                tag = "par" if idx % 2 == 0 else "impar"
                tabla.insert("", tk.END, values=cliente, tags=(tag,))

        tabla.pack(side="top", fill="both", expand=True)
        tabla.bind("<<TreeviewSelect>>", self.alSeleccionar)

        frame_botones = tk.Frame(contenedor, bg=colores["fondo_principal"])
        frame_botones.pack(fill="x", padx=12, pady=(4, 12))

        crear_boton_redondeado(frame_botones, texto="Agregar", comando=self.agregarClientesView, ancho=130, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["primario"], color_hover=colores["primario_hover"], color_texto=colores["texto_claro"], bg_padre=colores["fondo_principal"]).pack(side="right", padx=5)

        self.ButtonEditar = tk.Button(frame_botones, text="Editar", command=self.editarClientesView)
        estilizar_boton_accion(self.ButtonEditar, color_fondo=colores["texto_secundario"], color_hover=colores["primario_hover"], color_texto=colores["texto_claro"])
        self.ButtonEditar.pack(side="right", padx=5, ipadx=12, ipady=6)
        self.ButtonEditar.config(state=tk.DISABLED)
    def alSeleccionar(self,event):
            seleccion = event.widget.selection()
            if seleccion:
                valores = event.widget.item(seleccion[0], "values")
                self.id_seleccionado = valores[0]
                self.ButtonEditar.config(state="normal")
   
    def agregarClientesView(self):
        colores = obtener_colores()
        self.borrarPantalla()
        self.ventana.configure(bg=colores["fondo_principal"])

        contenedor = tk.Frame(self.ventana, bg=colores["fondo_principal"])
        contenedor.pack(fill="both", expand=True)
        self.crearMenuSuperior(contenedor)

        # --- CONFIGURACIÓN DEL SCROLL ---
        canvas = tk.Canvas(
            contenedor,
            bg=colores["fondo_principal"],
            highlightthickness=0,
            bd=0,
        )
        barra = tk.Scrollbar(contenedor, orient="vertical", command=canvas.yview)

        frame_form = tk.Frame(canvas, bg=colores["fondo_principal"])
        frame_form.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all")),
        )

        canvas.create_window((0, 0), window=frame_form, anchor="nw")
        canvas.configure(yscrollcommand=barra.set)

        canvas.pack(side="left", fill="both", expand=True)
        barra.pack(side="right", fill="y")
        # ---------------------------------

        Label(frame_form, text="DATOS DEL CLIENTE", font=("Arial", 13, "bold"), bg=colores["fondo_principal"], fg=colores["primario"]).pack(anchor="w", padx=16, pady=(12, 8))

        Label(frame_form, text="ingrese el nombre del cliente", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(4, 2), padx=16)
        self.nombre = Entry(frame_form, width=40)
        estilizar_entry(self.nombre)
        self.nombre.focus()
        self.nombre.pack(fill="x", pady=(0, 8), padx=16, ipady=5)

        Label(frame_form, text="ingrese el telefono del cliente", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(4, 2), padx=16)
        self.telefono = Entry(frame_form, width=40)
        estilizar_entry(self.telefono)
        self.telefono.pack(fill="x", pady=(0, 8), padx=16, ipady=5)

        Label(frame_form, text="ingrese el email del cliente", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(4, 2), padx=16)
        self.email = Entry(frame_form, width=40)
        estilizar_entry(self.email)
        self.email.pack(fill="x", pady=(0, 8), padx=16, ipady=5)

        Label(frame_form, text="calle:", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(4, 2), padx=16)
        self.calle = Entry(frame_form, width=40)
        estilizar_entry(self.calle)
        self.calle.pack(fill="x", pady=(0, 8), padx=16, ipady=5)

        Label(frame_form, text="numero", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(4, 2), padx=16)
        self.numero = Entry(frame_form, width=40)
        estilizar_entry(self.numero)
        self.numero.pack(fill="x", pady=(0, 8), padx=16, ipady=5)

        Label(frame_form, text="colonia", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(4, 2), padx=16)
        self.colonia = Entry(frame_form, width=40)
        estilizar_entry(self.colonia)
        self.colonia.pack(fill="x", pady=(0, 8), padx=16, ipady=5)

        Label(frame_form, text="ingrese la RFC del cliente", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(4, 2), padx=16)
        self.rfc = Entry(frame_form, width=40)
        estilizar_entry(self.rfc)
        self.rfc.pack(fill="x", pady=(0, 8), padx=16, ipady=5)

        Label(frame_form, text="ingrese la fecha de registro del cliente", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(4, 2), padx=16)
        self.registro = DateEntry(frame_form, selectmode="day", background=colores["primario"], foreground=colores["texto_claro"], bordercolor=colores["borde_campo"], headersbackground=colores["primario"], headersforeground=colores["texto_claro"], normalbackground=colores["fondo_campo"], normalforeground=colores["texto_primario"], font=("Arial", 10))
        self.registro.pack(fill="x", pady=(0, 8), padx=16, ipady=4)

        Label(frame_form, text="ingrese el estatus del cliente", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(4, 2), padx=16)
        datos = ("activo", "inactivo")
        self.estatus = ttk.Combobox(frame_form, values=datos, state="readonly", font=("Arial", 10))
        self.estatus.pack(fill="x", pady=(0, 10), padx=16, ipady=4)
        self.estatus.current(0)

        frame_botones = tk.Frame(frame_form, bg=colores["fondo_principal"])
        frame_botones.pack(pady=15)

        crear_boton_redondeado(frame_botones, texto="Agregar", comando=self.ejecutarTodoIns, ancho=130, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["primario"], color_hover=colores["primario_hover"], color_texto=colores["texto_claro"], bg_padre=colores["fondo_principal"]).pack(side="left", padx=6)

        crear_boton_redondeado(frame_botones, texto="Regresar", comando=self.mostrarClientesView, ancho=130, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["secundario"], color_hover=colores["secundario_hover"], color_texto=colores["texto_primario"], color_borde=colores["borde_campo"], bg_padre=colores["fondo_principal"]).pack(side="left", padx=6)

    def editarClientesView(self):
        colores = obtener_colores()
        self.borrarPantalla()
        self.ventana.configure(bg=colores["fondo_principal"])

        contenedor = tk.Frame(self.ventana, bg=colores["fondo_principal"])
        contenedor.pack(fill="both", expand=True)
        self.crearMenuSuperior(contenedor)

        canvas = tk.Canvas(
            contenedor,
            bg=colores["fondo_principal"],
            highlightthickness=0,
            bd=0,
        )
        barra = tk.Scrollbar(contenedor, orient="vertical", command=canvas.yview)
        frame_form = tk.Frame(canvas, bg=colores["fondo_principal"])
        frame_form.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all")),
        )
        canvas.create_window((0, 0), window=frame_form, anchor="nw")
        canvas.configure(yscrollcommand=barra.set)
        canvas.pack(side="left", fill="both", expand=True)
        barra.pack(side="right", fill="y")

        Label(frame_form, text=f"ID SELECCIONADO: {self.id_seleccionado}", font=("Arial", 12, "bold"), bg=colores["fondo_principal"], fg=colores["primario"]).pack(anchor="w", pady=(12, 8), padx=16)

        Label(frame_form, text="nombre", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(4, 2), padx=16)
        self.nombreAct = Entry(frame_form, width=40)
        estilizar_entry(self.nombreAct)
        self.nombreAct.pack(fill="x", pady=(0, 8), padx=16, ipady=5)

        Label(frame_form, text="telefono", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(4, 2), padx=16)
        self.telefonoAct = Entry(frame_form, width=40)
        estilizar_entry(self.telefonoAct)
        self.telefonoAct.pack(fill="x", pady=(0, 8), padx=16, ipady=5)

        Label(frame_form, text="email", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(4, 2), padx=16)
        self.emailAct = Entry(frame_form, width=40)
        estilizar_entry(self.emailAct)
        self.emailAct.pack(fill="x", pady=(0, 8), padx=16, ipady=5)

        Label(frame_form, text="calle:", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(4, 2), padx=16)
        self.calleAct = Entry(frame_form, width=40)
        estilizar_entry(self.calleAct)
        self.calleAct.pack(fill="x", pady=(0, 8), padx=16, ipady=5)

        Label(frame_form, text="numero", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(4, 2), padx=16)
        self.numeroAct = Entry(frame_form, width=40)
        estilizar_entry(self.numeroAct)
        self.numeroAct.pack(fill="x", pady=(0, 8), padx=16, ipady=5)

        Label(frame_form, text="colonia", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(4, 2), padx=16)
        self.coloniaAct = Entry(frame_form, width=40)
        estilizar_entry(self.coloniaAct)
        self.coloniaAct.pack(fill="x", pady=(0, 8), padx=16, ipady=5)

        Label(frame_form, text="RFC", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(4, 2), padx=16)
        self.rfcAct = Entry(frame_form, width=40)
        estilizar_entry(self.rfcAct)
        self.rfcAct.pack(fill="x", pady=(0, 8), padx=16, ipady=5)

        Label(frame_form, text="ingrese la fecha de registro del cliente", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(4, 2), padx=16)
        self.registroAct = DateEntry(frame_form, selectmode="day", background=colores["primario"], foreground=colores["texto_claro"], bordercolor=colores["borde_campo"], headersbackground=colores["primario"], headersforeground=colores["texto_claro"], normalbackground=colores["fondo_campo"], normalforeground=colores["texto_primario"], font=("Arial", 10))
        self.registroAct.pack(fill="x", pady=(0, 8), padx=16, ipady=4)

        Label(frame_form, text="ingrese el estatus del cliente", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(4, 2), padx=16)
        datos_estatus = ("activo", "inactivo")
        self.estatusAct = ttk.Combobox(
            frame_form, values=datos_estatus, state="readonly", font=("Arial", 10)
        )
        self.estatusAct.pack(fill="x", pady=(0, 10), padx=16, ipady=4)
        self.estatusAct.current(0)

        frame_botones = tk.Frame(frame_form, bg=colores["fondo_principal"])
        frame_botones.pack(pady=15)

        crear_boton_redondeado(frame_botones, texto="Borrar", comando=self.ejecutarTodobor, ancho=120, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["secundario"], color_hover=colores["secundario_hover"], color_texto=colores["texto_primario"], color_borde=colores["borde_campo"], bg_padre=colores["fondo_principal"]).pack(side="left", padx=6)

        crear_boton_redondeado(frame_botones, texto="Actualizar", comando=self.ejecutarTodoAct, ancho=130, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["primario"], color_hover=colores["primario_hover"], color_texto=colores["texto_claro"], bg_padre=colores["fondo_principal"]).pack(side="left", padx=6)

        crear_boton_redondeado(frame_botones, texto="Regresar", comando=self.mostrarClientesView, ancho=120, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["secundario"], color_hover=colores["secundario_hover"], color_texto=colores["texto_primario"], color_borde=colores["borde_campo"], bg_padre=colores["fondo_principal"]).pack(side="left", padx=6)

        cliente = self.buscarClientePorId(self.id_seleccionado)
        if cliente:
            self.nombreAct.delete(0, "end")
            self.nombreAct.insert(0, cliente[1])
            self.telefonoAct.delete(0, "end")
            self.telefonoAct.insert(0, cliente[2])
            self.emailAct.delete(0, "end")
            self.emailAct.insert(0, cliente[3])
            self.calleAct.delete(0, "end")
            self.calleAct.insert(0, cliente[4])
            self.numeroAct.delete(0, "end")
            self.numeroAct.insert(0, cliente[5])
            self.coloniaAct.delete(0, "end")
            self.coloniaAct.insert(0, cliente[6])
            self.rfcAct.delete(0, "end")
            self.rfcAct.insert(0, cliente[7])
            self.registroAct.set_date(cliente[8])
            self.estatusAct.set(cliente[9])
    def respuesta_sql(self, respuesta):
        if respuesta:
            messagebox.showinfo(title="::EXITO::", message="Accion exitosamente realizada")
        else:
            messagebox.showerror(title='VERIFIQUE ', message="Esta accion no pudo realizarse con exito")
    def mostrarClientesController(self):
        return clientesbd.Clientes.consultar()
    def agregarClientesController(self):
        cliente1 = clientesbd.Clientes(
            self.nombre.get(), self.telefono.get(), self.email.get(), 
            self.calle.get(), self.numero.get(), self.colonia.get(), 
            self.rfc.get(),self.registro.get_date(), self.estatus.get()
        )
        respuesta = cliente1.insertar()
        self.respuesta_sql(respuesta)
        del cliente1

    def editarClientesController(self):
        cliente1 = clientesbd.Clientes(
            self.nombreAct.get(), self.telefonoAct.get(), self.emailAct.get(), 
            self.calleAct.get(), self.numeroAct.get(), self.coloniaAct.get(), 
            self.rfcAct.get(), self.registroAct.get_date(), self.estatusAct.get()
        )
        respuesta = cliente1.actualizar(self.id_seleccionado)
        self.respuesta_sql(respuesta)
        del cliente1

    def borrarClientesController(self, cliente_id):
        respuesta = clientesbd.Clientes.eliminar(self.id_seleccionado)
        self.respuesta_sql(respuesta)
    def buscarClientePorId(self, cliente_id):
        cliente = clientesbd.Clientes.consultarPorID(cliente_id)
        return cliente