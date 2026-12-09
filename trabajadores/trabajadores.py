from tkinter import * 
from tkinter import messagebox
import tkinter as tk
from tkinter import ttk 
from clientes import clientesbd
from tkcalendar import DateEntry
import conexionbd
from trabajadores import trabajadoresbd
from estilos import obtener_colores, estilizar_entry, crear_boton_redondeado, estilizar_boton_menu, estilizar_tabla, estilizar_boton_accion, estilizar_combobox, estilizar_dateentry

class TrabajadoresMVC():
    def __init__(self, ventana, funcionMenu):
        colores = obtener_colores()
        self.ventana = ventana
        self.crearMenuSuperior = funcionMenu
        self.ventana.geometry("800x600")
        self.ventana.configure(bg=colores["fondo_principal"])
        self.mostrarTrabajadoresView()

    def borrarPantalla(self):
        for widget in self.ventana.winfo_children():
            widget.destroy()
    def ejecutarTodoIns(self):
        self.agregarTrabajadoresController()
        self.borrarPantalla()
        self.agregarTrabajadoresView()
    def ejecutarTodoAct(self):
        respuesta = messagebox.askyesno("advertencia", "seguro que deseas actualizar?")
        if respuesta:
            self.editartrabajadoresController()
            self.borrarPantalla()
            self.mostrarTrabajadoresView()
        else:
            self.borrarPantalla()
            self.editarTrabajadoresView()
    def ejecutarTodobor(self):
        respuesta = messagebox.askyesno("advertencia", "seguro que deseas borrar?")
        if respuesta:
            self.borrarTrabajadoresController()
            self.borrarPantalla()
            self.mostrarTrabajadoresView()
        else:
            self.borrarPantalla()
            self.editarTrabajadoresView()
    def mostrarTrabajadoresView(self):
        colores = obtener_colores()
        self.borrarPantalla()
        self.ventana.configure(bg=colores["fondo_principal"])

        contenedor = tk.Frame(self.ventana, bg=colores["fondo_principal"])
        contenedor.pack(fill="both", expand=True)
        self.crearMenuSuperior(contenedor)

        Label(contenedor, text="TRABAJADORES", font=("Arial", 14, "bold"), bg=colores["fondo_principal"], fg=colores["primario"]).pack(anchor="w", padx=12, pady=(10, 4))

        frame_tabla = tk.Frame(contenedor, bg=colores["fondo_campo"], highlightbackground=colores["borde_campo"], highlightthickness=1)
        frame_tabla.pack(fill="both", expand=True, padx=12, pady=6)

        columnas = ("id", "nombre", "apellido P", "apellido M", "username","password", "puesto", "telefono ", "email", "Estatus", "fechaRegistro")
        tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings")
        estilizar_tabla(tabla)

        datos = self.mostrarTrabajadoresController()

        for col in columnas:
            tabla.heading(col, text=col.strip().upper())
            tabla.column(col, width=85, anchor="center")

        if datos:
            for idx, trabajador in enumerate(datos):
                tag = "par" if idx % 2 == 0 else "impar"
                tabla.insert("", tk.END, values=trabajador, tags=(tag,))

        tabla.pack(side="top", fill="both", expand=True)
        tabla.bind("<<TreeviewSelect>>", self.alSeleccionar)

        frame_botones = tk.Frame(contenedor, bg=colores["fondo_principal"])
        frame_botones.pack(fill="x", padx=12, pady=(4, 12))

        crear_boton_redondeado(frame_botones, texto="Agregar", comando=self.agregarTrabajadoresView, ancho=130, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["primario"], color_hover=colores["primario_hover"], color_texto=colores["texto_claro"], bg_padre=colores["fondo_principal"]).pack(side="right", padx=5)

        self.ButtonEditar = tk.Button(
            frame_botones, text="Editar", command=self.editarTrabajadoresView
        )
        estilizar_boton_accion(self.ButtonEditar, color_fondo=colores["secundario"], color_hover=colores["primario_hover"], color_texto=colores["texto_claro"],)
        self.ButtonEditar.pack(side="right", padx=5, ipadx=12, ipady=6)
        self.ButtonEditar.config(state=tk.DISABLED)
    def alSeleccionar(self,event):
        colores = obtener_colores()
        seleccion = event.widget.selection()
        if seleccion:
            valores = event.widget.item(seleccion[0], "values")
            self.id_seleccionado = valores[0]
            self.ButtonEditar.config(state="normal", bg=colores["primario"], fg=colores["texto_claro"])

    def agregarTrabajadoresView(self):
        colores = obtener_colores()
        self.borrarPantalla()
        self.ventana.configure(bg=colores["fondo_principal"])

        contenedor = tk.Frame(self.ventana, bg=colores["fondo_principal"])
        contenedor.pack(fill="both", expand=True)
        self.crearMenuSuperior(contenedor)

        canvas = tk.Canvas(contenedor, bg=colores["fondo_principal"], highlightthickness=0, bd=0)
        barra = tk.Scrollbar(contenedor, orient="vertical", command=canvas.yview)
        frame_form = tk.Frame(canvas, bg=colores["fondo_principal"])
        frame_form.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=frame_form, anchor="nw")
        canvas.configure(yscrollcommand=barra.set)
        canvas.pack(side="left", fill="both", expand=True)
        barra.pack(side="right", fill="y")

        frame_form.grid_columnconfigure(0, weight=1, minsize=240)
        frame_form.grid_columnconfigure(1, weight=1, minsize=240)
        frame_form.grid_columnconfigure(2, weight=1, minsize=240)

        Label(frame_form, text="DATOS DEL TRABAJADOR", font=("Arial", 13, "bold"), bg=colores["fondo_principal"], fg=colores["primario"]).grid(row=0, column=0, columnspan=3, sticky="w", padx=16, pady=(12, 10))

        # --- FILA 1: Nombre | Apellido Paterno | Apellido Materno ---
        Label(frame_form, text="ingrese el nombre del trabajador", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=1, column=0, sticky="w", pady=(4, 2), padx=16)
        self.nombre = Entry(frame_form, width=30)
        estilizar_entry(self.nombre)
        self.nombre.focus()
        self.nombre.grid(row=2, column=0, sticky="ew", pady=(0, 10), padx=16, ipady=5)

        Label(frame_form, text="ingrese el apellido paterno del trabajador", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=1, column=1, sticky="w", pady=(4, 2), padx=16)
        self.apellidoP = Entry(frame_form, width=30)
        estilizar_entry(self.apellidoP)
        self.apellidoP.grid(row=2, column=1, sticky="ew", pady=(0, 10), padx=16, ipady=5)

        Label(frame_form, text="ingrese el apellido materno del trabajador", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=1, column=2, sticky="w", pady=(4, 2), padx=16)
        self.apellidoM = Entry(frame_form, width=30)
        estilizar_entry(self.apellidoM)
        self.apellidoM.grid(row=2, column=2, sticky="ew", pady=(0, 10), padx=16, ipady=5)

        # --- FILA 2: Usuario | Contraseña | Puesto ---
        Label(frame_form, text="username:", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=3, column=0, sticky="w", pady=(4, 2), padx=16)
        self.username = Entry(frame_form, width=30)
        estilizar_entry(self.username)
        self.username.grid(row=4, column=0, sticky="ew", pady=(0, 10), padx=16, ipady=5)

        Label(frame_form, text="password:", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=3, column=1, sticky="w", pady=(4, 2), padx=16)
        self.password = Entry(frame_form, width=30, show="*")
        estilizar_entry(self.password)
        self.password.grid(row=4, column=1, sticky="ew", pady=(0, 10), padx=16, ipady=5)

        Label(frame_form, text="puesto", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=3, column=2, sticky="w", pady=(4, 2), padx=16)

        self.puestos_base = [
            "herrero especialista",
            "soldador certificado",
            "armador industrial",
            "pintor industrial",
            "soldador argonero",
            "tornero / fresador",
            "auxiliar de taller",
            "auxiliar general (disponible)",
            "supervisor sistemas",
        ]

        if conexionbd.obtener_rol_actual() == "ing.Admin":
            puestos_disponibles = self.puestos_base + ["administrador principal"]
        else:
            puestos_disponibles = self.puestos_base

        self.puesto = ttk.Combobox(frame_form, values=puestos_disponibles, state="readonly", font=("Arial", 10))
        estilizar_combobox(self.puesto)
        self.puesto.grid(row=4, column=2, sticky="ew", pady=(0, 10), padx=16, ipady=4)
        self.puesto.current(0)

        # --- FILA 3: Teléfono | E-mail | Estatus ---
        Label(frame_form, text="ingrese la telefono del trabajador", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=5, column=0, sticky="w", pady=(4, 2), padx=16)
        self.telefono = Entry(frame_form, width=30)
        estilizar_entry(self.telefono)
        self.telefono.grid(row=6, column=0, sticky="ew", pady=(0, 10), padx=16, ipady=5)

        Label(frame_form, text="ingrese EL email del trabajador", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=5, column=1, sticky="w", pady=(4, 2), padx=16)
        self.email = Entry(frame_form, width=30)
        estilizar_entry(self.email)
        self.email.grid(row=6, column=1, sticky="ew", pady=(0, 10), padx=16, ipady=5)

        Label(frame_form, text="ingrese el estatus del trabajador", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=5, column=2, sticky="w", pady=(4, 2), padx=16)
        datos = ("activo", "inactivo")
        self.estatus = ttk.Combobox(frame_form, values=datos, state="readonly", font=("Arial", 10))
        estilizar_combobox(self.estatus)
        self.estatus.grid(row=6, column=2, sticky="ew", pady=(0, 10), padx=16, ipady=4)
        self.estatus.current(0)

        # --- FILA 4: Fecha de registro y Botones ---
        Label(frame_form, text="ingrese la fecha de registro del trabajador", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=7, column=0, sticky="w", pady=(4, 2), padx=16)
        self.registro = DateEntry(frame_form, selectmode="day", background=colores["primario"], foreground=colores["texto_claro"], bordercolor=colores["borde_campo"], headersbackground=colores["primario"], headersforeground=colores["texto_claro"], normalbackground=colores["fondo_campo"], normalforeground=colores["texto_primario"], font=("Arial", 10))
        estilizar_dateentry(self.registro)
        self.registro.grid(row=8, column=0, sticky="ew", pady=(0, 10), padx=16, ipady=4)

        frame_botones = tk.Frame(frame_form, bg=colores["fondo_principal"])
        frame_botones.grid(row=8, column=1, columnspan=2, sticky="e", padx=16, pady=15)

        crear_boton_redondeado(frame_botones, texto="Regresar", comando=self.mostrarTrabajadoresView, ancho=130, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["secundario"], color_hover=colores["secundario_hover"], color_texto=colores["texto_primario"], color_borde=colores["borde_campo"], bg_padre=colores["fondo_principal"]).pack(side="left", padx=6)
        crear_boton_redondeado(frame_botones, texto="Agregar", comando=self.ejecutarTodoIns, ancho=130, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["primario"], color_hover=colores["primario_hover"], color_texto=colores["texto_claro"], bg_padre=colores["fondo_principal"]).pack(side="left", padx=6)

    def editarTrabajadoresView(self):
        colores = obtener_colores()
        self.borrarPantalla()
        self.ventana.configure(bg=colores["fondo_principal"])

        contenedor = tk.Frame(self.ventana, bg=colores["fondo_principal"])
        contenedor.pack(fill="both", expand=True)
        self.crearMenuSuperior(contenedor)

        canvas = tk.Canvas(contenedor, bg=colores["fondo_principal"], highlightthickness=0, bd=0)
        barra = tk.Scrollbar(contenedor, orient="vertical", command=canvas.yview)
        frame_form = tk.Frame(canvas, bg=colores["fondo_principal"])
        frame_form.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=frame_form, anchor="nw")
        canvas.configure(yscrollcommand=barra.set)
        canvas.pack(side="left", fill="both", expand=True)
        barra.pack(side="right", fill="y")

        frame_form.grid_columnconfigure(0, weight=1, minsize=240)
        frame_form.grid_columnconfigure(1, weight=1, minsize=240)
        frame_form.grid_columnconfigure(2, weight=1, minsize=240)

        Label(frame_form, text=f"EDITAR EMPLEADO - ID: {self.id_seleccionado}", font=("Arial", 13, "bold"), bg=colores["fondo_principal"], fg=colores["primario"]).grid(row=0, column=0, columnspan=3, sticky="w", pady=(12, 10), padx=16)

        # --- FILA 1: Nombre | Apellido Paterno | Apellido Materno ---
        Label(frame_form, text="nombre", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=1, column=0, sticky="w", pady=(4, 2), padx=16)
        self.nombreAct = Entry(frame_form, width=30)
        estilizar_entry(self.nombreAct)
        self.nombreAct.grid(row=2, column=0, sticky="ew", pady=(0, 10), padx=16, ipady=5)

        Label(frame_form, text="apellido paterno", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=1, column=1, sticky="w", pady=(4, 2), padx=16)
        self.apellidoPAct = Entry(frame_form, width=30)
        estilizar_entry(self.apellidoPAct)
        self.apellidoPAct.grid(row=2, column=1, sticky="ew", pady=(0, 10), padx=16, ipady=5)

        Label(frame_form, text="apellido materno", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=1, column=2, sticky="w", pady=(4, 2), padx=16)
        self.apellidoMAct = Entry(frame_form, width=30)
        estilizar_entry(self.apellidoMAct)
        self.apellidoMAct.grid(row=2, column=2, sticky="ew", pady=(0, 10), padx=16, ipady=5)

        # --- FILA 2: Usuario | Puesto | E-mail ---
        Label(frame_form, text="username", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=3, column=0, sticky="w", pady=(4, 2), padx=16)
        self.usernameAct = Entry(frame_form, width=30)
        estilizar_entry(self.usernameAct)
        self.usernameAct.grid(row=4, column=0, sticky="ew", pady=(0, 10), padx=16, ipady=5)

        Label(frame_form, text="puesto", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=3, column=1, sticky="w", pady=(4, 2), padx=16)
        puestos_base = [
            "herrero especialista",
            "soldador certificado",
            "armador industrial",
            "pintor industrial",
            "soldador argonero",
            "tornero / fresador",
            "auxiliar de taller",
            "auxiliar general (disponible)",
            "supervisor sistemas",
        ]
        if conexionbd.obtener_rol_actual() == "ing.Admin":
            puestos_act_disponibles = puestos_base + ["administrador principal"]
        else:
            puestos_act_disponibles = puestos_base

        self.puestoAct = ttk.Combobox(frame_form, values=puestos_act_disponibles, state="readonly", font=("Arial", 10))
        estilizar_combobox(self.puestoAct)
        self.puestoAct.grid(row=4, column=1, sticky="ew", pady=(0, 10), padx=16, ipady=4)
        self.puestoAct.current(0)

        Label(frame_form, text="email", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=3, column=2, sticky="w", pady=(4, 2), padx=16)
        self.emailAct = Entry(frame_form, width=30)
        estilizar_entry(self.emailAct)
        self.emailAct.grid(row=4, column=2, sticky="ew", pady=(0, 10), padx=16, ipady=5)

        # --- FILA 3: Teléfono | Password | Estatus ---
        Label(frame_form, text="telefono", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=5, column=0, sticky="w", pady=(4, 2), padx=16)
        self.telefonoAct = Entry(frame_form, width=30)
        estilizar_entry(self.telefonoAct)
        self.telefonoAct.grid(row=6, column=0, sticky="ew", pady=(0, 10), padx=16, ipady=5)

        Label(frame_form, text="password", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=5, column=1, sticky="w", pady=(4, 2), padx=16)
        self.passwordAct = Entry(frame_form, width=30, show="*")
        estilizar_entry(self.passwordAct)
        self.passwordAct.grid(row=6, column=1, sticky="ew", pady=(0, 10), padx=16, ipady=5)

        Label(frame_form, text="ingrese el estatus del trabajador", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=5, column=2, sticky="w", pady=(4, 2), padx=16)
        self.estatusAct = ttk.Combobox(frame_form, values=("activo", "inactivo"), state="readonly", font=("Arial", 10))
        estilizar_combobox(self.estatusAct)
        self.estatusAct.grid(row=6, column=2, sticky="ew", pady=(0, 10), padx=16, ipady=4)
        self.estatusAct.current(0)

        # --- FILA 4: Fecha de registro y Botones ---
        Label(frame_form, text="ingrese la fecha de registro del trabajador", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=7, column=0, sticky="w", pady=(4, 2), padx=16)
        self.registroAct = DateEntry(frame_form, selectmode="day", background=colores["primario"], foreground=colores["texto_claro"], bordercolor=colores["borde_campo"], headersbackground=colores["primario"], headersforeground=colores["texto_claro"], normalbackground=colores["fondo_campo"], normalforeground=colores["texto_primario"], font=("Arial", 10))
        estilizar_dateentry(self.registroAct)
        self.registroAct.grid(row=8, column=0, sticky="ew", pady=(0, 10), padx=16, ipady=4)

        frame_botones = tk.Frame(frame_form, bg=colores["fondo_principal"])
        frame_botones.grid(row=8, column=1, columnspan=2, sticky="e", padx=16, pady=15)

        crear_boton_redondeado(frame_botones, texto="Borrar", comando=self.ejecutarTodobor, ancho=110, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["secundario"], color_hover=colores["secundario_hover"], color_texto=colores["texto_primario"], color_borde=colores["borde_campo"], bg_padre=colores["fondo_principal"]).pack(side="left", padx=4)
        crear_boton_redondeado(frame_botones, texto="Regresar", comando=self.mostrarTrabajadoresView, ancho=110, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["secundario"], color_hover=colores["secundario_hover"], color_texto=colores["texto_primario"], color_borde=colores["borde_campo"], bg_padre=colores["fondo_principal"]).pack(side="left", padx=4)
        crear_boton_redondeado(frame_botones, texto="Actualizar", comando=self.ejecutarTodoAct, ancho=120, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["primario"], color_hover=colores["primario_hover"], color_texto=colores["texto_claro"], bg_padre=colores["fondo_principal"]).pack(side="left", padx=4)

        trabajador = self.buscarTrabajadorPorId(self.id_seleccionado)
        if trabajador:
            self.nombreAct.delete(0, "end")
            self.nombreAct.insert(0, trabajador[1])
            self.apellidoPAct.delete(0, "end")
            self.apellidoPAct.insert(0, trabajador[2])
            self.apellidoMAct.delete(0, "end")
            self.apellidoMAct.insert(0, trabajador[3])
            self.usernameAct.delete(0, "end")
            self.usernameAct.insert(0, trabajador[4])
            self.passwordAct.delete(0, "end")
            self.passwordAct.insert(0, trabajador[5])
            puesto_bd = (trabajador[6] or "").strip()
            if puesto_bd:
                valores_actuales = list(self.puestoAct["values"])
                if puesto_bd not in valores_actuales:
                    valores_actuales.append(puesto_bd)
                    self.puestoAct["values"] = valores_actuales
                self.puestoAct.set(puesto_bd)
            else:
                self.puestoAct.current(0)
            self.telefonoAct.insert(0, trabajador[7])
            self.emailAct.delete(0, "end")
            self.emailAct.insert(0, trabajador[8])
            self.estatusAct.set(trabajador[9])
            self.registroAct.set_date(trabajador[10])

    def respuesta_sql(self, respuesta):
        if respuesta:
            messagebox.showinfo(title="::EXITO::", message="Accion exitosamente realizada")
        else:
            messagebox.showerror(title='VERIFIQUE ', message="Esta accion no pudo realizarse con exito")

    def mostrarTrabajadoresController(self):
        return trabajadoresbd.Trabajadores.consultar()
    def agregarTrabajadoresController(self):
        trabajador = trabajadoresbd.Trabajadores(
            self.nombre.get(),
            self.apellidoP.get(),
            self.apellidoM.get(),
            self.username.get(),
            self.password.get(),
            self.puesto.get(),
            self.telefono.get(),
            self.email.get(),
            self.estatus.get(),
            self.registro.get_date()
        )
        respuesta = trabajador.insertar()
        self.respuesta_sql(respuesta)
        del trabajador
    def editartrabajadoresController(self):
        trabajador = trabajadoresbd.Trabajadores(
            self.nombreAct.get(),
            self.apellidoPAct.get(),
            self.apellidoMAct.get(),
            self.usernameAct.get(),
            self.passwordAct.get(),
            self.puestoAct.get(),
            self.telefonoAct.get(),
            self.emailAct.get(),
            self.estatusAct.get(),
            self.registroAct.get_date()
        )
        respuesta = trabajador.actualizar(self.id_seleccionado)
        self.respuesta_sql(respuesta)
        del trabajador

    def borrarTrabajadoresController(self):
        respuesta = trabajadoresbd.Trabajadores.eliminar(self.id_seleccionado)
        self.respuesta_sql(respuesta)
    def buscarTrabajadorPorId (self, id):
        return trabajadoresbd.Trabajadores.consultarPorID(id)