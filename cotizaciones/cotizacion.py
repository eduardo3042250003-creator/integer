from tkinter import * 
from tkinter import messagebox
import tkinter as tk
from tkinter import ttk 
from clientes import clientesbd
from tkcalendar import DateEntry
from cotizaciones import cotizacionbd
from estilos import obtener_colores
from materiales import materialesbd
from datetime import date, datetime, timedelta
from materiales.materilaes import MaterialesMVC
from estilos import obtener_colores, estilizar_entry, crear_boton_redondeado, estilizar_tabla, estilizar_combobox, estilizar_dateentry

class CotizacionesMVC():
    def __init__(self, ventana, funcionMenu):
        colores = obtener_colores()
        self.ventana = ventana
        self.crearMenuSuperior = funcionMenu
        self.ventana.geometry("800x600")
        self.ventana.configure(bg=colores["fondo_principal"])
        self.mostrarCotizacionesView()
    def borrarPantalla(self):
        for widget in self.ventana.winfo_children():
            widget.destroy()
    ##par llamar y tener conexion con el modulo de materiales
    def irAMaterialesMVC(self,cotizacion_id, tipo, id_mat):
        print("Tipo de acción:", tipo)
        MaterialesMVC(self.ventana, self.crearMenuSuperior, cotizacion_id, tipo,id_mat)
    def ejecutarTodoIns (self,datos,idcl,trabajadores,idTrabajadores):
        self.agregarCotizacionController(datos,idcl,trabajadores,idTrabajadores)
        self.borrarPantalla()
        self.mostrarCotizacionesView()
    def ejecutarTodoAct(self,datos,idcl,trabajadores,idTrabajadores,estado):
        respuesta = messagebox.askyesno("advertencia", "seguro que deseas actualizar?")
        if respuesta:
            self.editarCotizacionController(datos,idcl,trabajadores,idTrabajadores)
            self.borrarPantalla()
            if estado =="aceptado":
                self.irAMaterialesMVC( None, "validar", None)
            else:
                self.mostrarCotizacionesView()
        else:
            self.borrarPantalla()
            self.mostrarCotizacionesView()
    

    def mostrarCotizacionesView(self):
        colores = obtener_colores()
        self.borrarPantalla()
        self.ventana.configure(bg=colores["fondo_principal"])

        contenedor = tk.Frame(self.ventana, bg=colores["fondo_principal"])
        contenedor.pack(fill="both", expand=True)
        self.crearMenuSuperior(contenedor)

        frame_principal = tk.Frame(contenedor, bg=colores["fondo_principal"])
        frame_principal.pack(fill="both", expand=True, padx=12, pady=12)
        frame_principal.grid_columnconfigure(0, weight=1, uniform="mitad")
        frame_principal.grid_columnconfigure(1, weight=1, uniform="mitad")
        frame_principal.grid_rowconfigure(0, weight=1)

        frame_izq = tk.Frame(frame_principal, bg=colores["fondo_principal"])
        frame_izq.grid(row=0, column=0, sticky="nsew", padx=(0, 8))

        Label(frame_izq, text="COTIZACIONES", font=("Arial", 13, "bold"), bg=colores["fondo_principal"], fg=colores["primario"]).pack(anchor="w", pady=(4, 8))

        frame_tabla_cot = tk.Frame(frame_izq, bg=colores["fondo_campo"], highlightbackground=colores["borde_campo"], highlightthickness=1)
        frame_tabla_cot.pack(fill="both", expand=True, pady=4)

        columnas_cot = ("Id", "Cliente", "presupuesto", "Descrip.", "estatus")
        tabla_cot = ttk.Treeview(frame_tabla_cot, columns=columnas_cot, show="headings")
        estilizar_tabla(tabla_cot)

        datos_cot = self.mostrarCotizacionesController()

        for col in columnas_cot:
            tabla_cot.heading(col, text=col.strip().upper())
            tabla_cot.column(col, width=65, minwidth=45, anchor="center", stretch=True)

        if datos_cot:
            for idx, item in enumerate(datos_cot):
                tabla_cot.insert("", tk.END, values=item, tags=("par" if idx % 2 == 0 else "impar",))

        tabla_cot.pack(side="top", fill="both", expand=True)
        tabla_cot.bind("<<TreeviewSelect>>", self.alSeleccionarCotizacion)

        frame_botones_cot = tk.Frame(frame_izq, bg=colores["fondo_principal"])
        frame_botones_cot.pack(fill="x", pady=8)

        crear_boton_redondeado(frame_botones_cot, texto="Agregar", comando=self.agregarCotizacionView, ancho=115, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["primario"], color_hover=colores["primario_hover"], color_texto=colores["texto_claro"], bg_padre=colores["fondo_principal"]).pack(side="right", padx=5)

        self.btnEditarCot = tk.Button(frame_botones_cot, text="Editar", command=self.editarcotizacionesview, bg=colores["secundario"], fg=colores["texto_primario"], disabledforeground=colores["texto_secundario"], activebackground=colores["primario_hover"], activeforeground=colores["texto_claro"], relief="flat", bd=0, font=("Arial", 9, "bold"), cursor="hand2")
        self.btnEditarCot.pack(side="right", padx=5, ipadx=14, ipady=7)
        self.btnEditarCot.config(state=tk.DISABLED)

#---------------------------------- MATRIALES DERECHA--------------------------------
        frame_der = tk.Frame(frame_principal, bg=colores["fondo_principal"])
        frame_der.grid(row=0, column=1, sticky="nsew", padx=(8, 0))

        Label(frame_der, text="MATERIALES", font=("Arial", 13, "bold"), bg=colores["fondo_principal"], fg=colores["primario"]).pack(anchor="w", pady=(4, 8))

        frame_tabla_mat = tk.Frame(frame_der, bg=colores["fondo_campo"], highlightbackground=colores["borde_campo"], highlightthickness=1)
        frame_tabla_mat.pack(fill="both", expand=True, pady=4)

        columnas_mat = ("ID", "Material", "Descrip.", "Can.", "Prec", "Total")
        self.tabla_mat = ttk.Treeview(frame_tabla_mat, columns=columnas_mat, show="headings")
        estilizar_tabla(self.tabla_mat)

        for col in columnas_mat:
            self.tabla_mat.heading(col, text=col.strip().upper())
            self.tabla_mat.column(col, width=55, minwidth=40, anchor="center", stretch=True)

        self.tabla_mat.pack(side="top", fill="both", expand=True)
        self.tabla_mat.bind("<<TreeviewSelect>>", self.alSeleccionarMaterial)

        frame_botones_mat = tk.Frame(frame_der, bg=colores["fondo_principal"])
        frame_botones_mat.pack(fill="x", pady=8)

        self.btnAgregarMat = tk.Button(frame_botones_mat, text="Agregar", command=lambda: self.irAMaterialesMVC(self.id_cot_seleccionado, "agregar", None), bg=colores["secundario"], fg=colores["texto_primario"], disabledforeground=colores["texto_secundario"], activebackground=colores["primario_hover"], activeforeground=colores["texto_claro"], relief="flat", bd=0, font=("Arial", 9, "bold"), cursor="hand2")
        self.btnAgregarMat.pack(side="right", padx=5, ipadx=14, ipady=7)
        self.btnAgregarMat.config(state=tk.DISABLED)

        self.btnEditarMat = tk.Button(frame_botones_mat, text="Editar", command=lambda: self.irAMaterialesMVC(self.id_cot_seleccionado, "editar", self.id_mat_seleccionado), bg=colores["secundario"], fg=colores["texto_primario"], disabledforeground=colores["texto_secundario"], activebackground=colores["primario_hover"], activeforeground=colores["texto_claro"], relief="flat", bd=0, font=("Arial", 9, "bold"), cursor="hand2")
        self.btnEditarMat.pack(side="right", padx=5, ipadx=14, ipady=7)
        self.btnEditarMat.config(state=tk.DISABLED)

    def agregarCotizacionView(self):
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

        frame_form.grid_columnconfigure(0, weight=1, minsize=230)
        frame_form.grid_columnconfigure(1, weight=1, minsize=230)
        frame_form.grid_columnconfigure(2, weight=1, minsize=230)

        Label(frame_form, text="DATOS DE LA COTIZACIÓN", font=("Arial", 13, "bold"), bg=colores["fondo_principal"], fg=colores["primario"]).grid(row=0, column=0, columnspan=3, sticky="w", padx=16, pady=(12, 10))

        datos, idcl = self.consultarClientes()
        trabajadores, idTrabajadores = self.consultartrabajadores()

        # --- FILA 1: Cliente | Revisado por | Fecha estimada ---
        Label(frame_form, text="seleccione cliente", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=1, column=0, sticky="w", padx=16, pady=(4, 2))
        self.idcliente = ttk.Combobox(frame_form, values=datos, state="readonly", font=("Arial", 10))
        estilizar_combobox(self.idcliente)
        self.idcliente.grid(row=2, column=0, sticky="ew", padx=16, pady=(0, 12), ipady=4)

        Label(frame_form, text="ingrese el usuario que reviso", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=1, column=1, sticky="w", padx=16, pady=(4, 2))
        self.revisado = ttk.Combobox(frame_form, values=trabajadores, state="readonly", font=("Arial", 10))
        estilizar_combobox(self.revisado)
        self.revisado.grid(row=2, column=1, sticky="ew", padx=16, pady=(0, 12), ipady=4)

        Label(frame_form, text="ingrese la fecha estimada de entrega", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=1, column=2, sticky="w", padx=16, pady=(4, 2))
        self.registro = DateEntry(frame_form, selectmode="day", background=colores["primario"], foreground=colores["texto_claro"], bordercolor=colores["borde_campo"], headersbackground=colores["primario"], headersforeground=colores["texto_claro"], normalbackground=colores["fondo_campo"], normalforeground=colores["texto_primario"], font=("Arial", 10))
        estilizar_dateentry(self.registro)
        self.registro.grid(row=2, column=2, sticky="ew", padx=16, pady=(0, 12), ipady=4)

        # --- FILAS SIGUIENTES IZQUIERDA: Empleados y Presupuesto ---
        Label(frame_form, text="ingrese cuantos empleados necesita", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=3, column=0, sticky="w", padx=16, pady=(4, 2))
        self.numEmpleados = Entry(frame_form, width=28)
        estilizar_entry(self.numEmpleados)
        self.numEmpleados.grid(row=4, column=0, sticky="ew", padx=16, pady=(0, 12), ipady=5)

        Label(frame_form, text="presupuesto del cliente", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=5, column=0, sticky="w", padx=16, pady=(4, 2))
        self.presupuesto = Entry(frame_form, width=28)
        estilizar_entry(self.presupuesto)
        self.presupuesto.grid(row=6, column=0, sticky="ew", padx=16, pady=(0, 12), ipady=5)

        # --- BLOQUE DERECHO: Descripción ---
        Label(frame_form, text="ingrese descripcion del proyecto:", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=3, column=1, columnspan=2, sticky="w", padx=16, pady=(4, 2))
        self.descripcion = Entry(frame_form, width=40)
        estilizar_entry(self.descripcion)
        self.descripcion.grid(row=4, column=1, columnspan=2, rowspan=3, sticky="nsew", padx=16, pady=(0, 12), ipady=28)

        # --- BOTONES ABAJO A LA DERECHA ---
        frame_botones = tk.Frame(frame_form, bg=colores["fondo_principal"])
        frame_botones.grid(row=7, column=1, columnspan=2, sticky="e", padx=16, pady=15)

        crear_boton_redondeado(frame_botones, texto="Regresar", comando=self.mostrarCotizacionesView, ancho=130, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["secundario"], color_hover=colores["secundario_hover"], color_texto=colores["texto_primario"], color_borde=colores["borde_campo"], bg_padre=colores["fondo_principal"]).pack(side="left", padx=6)
        crear_boton_redondeado(frame_botones, texto="Agregar", comando=lambda: self.ejecutarTodoIns(datos, idcl, trabajadores, idTrabajadores), ancho=130, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["primario"], color_hover=colores["primario_hover"], color_texto=colores["texto_claro"], bg_padre=colores["fondo_principal"]).pack(side="left", padx=6)
    
    def editarcotizacionesview(self):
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

        frame_form.grid_columnconfigure(0, weight=1, minsize=230)
        frame_form.grid_columnconfigure(1, weight=1, minsize=230)
        frame_form.grid_columnconfigure(2, weight=1, minsize=230)

        Label(frame_form, text=f"EDITAR COTIZACIÓN #{self.id_cot_seleccionado}", font=("Arial", 13, "bold"), bg=colores["fondo_principal"], fg=colores["primario"]).grid(row=0, column=0, columnspan=3, sticky="w", padx=16, pady=(12, 10))

        datos, idcl = self.consultarClientes()
        trabajadores, idTrabajadores = self.consultartrabajadores()

        # --- FILA 1: Cliente | Revisado por | Fecha estimada ---
        Label(frame_form, text="seleccione cliente", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=1, column=0, sticky="w", padx=16, pady=(4, 2))
        self.idclienteAct = ttk.Combobox(frame_form, values=datos, state="readonly", font=("Arial", 10))
        estilizar_combobox(self.idclienteAct)
        self.idclienteAct.grid(row=2, column=0, sticky="ew", padx=16, pady=(0, 12), ipady=4)

        Label(frame_form, text="ingrese el usuario que reviso", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=1, column=1, sticky="w", padx=16, pady=(4, 2))
        self.revisadoAct = ttk.Combobox(frame_form, values=trabajadores, state="readonly", font=("Arial", 10))
        estilizar_combobox(self.revisadoAct)
        self.revisadoAct.grid(row=2, column=1, sticky="ew", padx=16, pady=(0, 12), ipady=4)

        Label(frame_form, text="ingrese la fecha estimada de entrega", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=1, column=2, sticky="w", padx=16, pady=(4, 2))
        self.registroAct = DateEntry(frame_form, selectmode="day", background=colores["primario"], foreground=colores["texto_claro"], bordercolor=colores["borde_campo"], headersbackground=colores["primario"], headersforeground=colores["texto_claro"], normalbackground=colores["fondo_campo"], normalforeground=colores["texto_primario"], font=("Arial", 10))
        estilizar_dateentry(self.registroAct)
        self.registroAct.grid(row=2, column=2, sticky="ew", padx=16, pady=(0, 12), ipady=4)

        # --- COLUMNA IZQUIERDA: Empleados, Presupuesto, Estatus y Orden de Compra ---
        Label(frame_form, text="ingrese cuantos empleados necesita", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=3, column=0, sticky="w", padx=16, pady=(4, 2))
        self.numEmpleadosAct = Entry(frame_form, width=28)
        estilizar_entry(self.numEmpleadosAct)
        self.numEmpleadosAct.grid(row=4, column=0, sticky="ew", padx=16, pady=(0, 10), ipady=5)

        Label(frame_form, text="presupuesto del cliente", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=5, column=0, sticky="w", padx=16, pady=(4, 2))
        self.presupuestoAct = Entry(frame_form, width=28)
        estilizar_entry(self.presupuestoAct)
        self.presupuestoAct.grid(row=6, column=0, sticky="ew", padx=16, pady=(0, 10), ipady=5)

        Label(frame_form, text="estatus de la cotización:", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=7, column=0, sticky="w", padx=16, pady=(4, 2))
        self.estatusAct = ttk.Combobox(frame_form, values=("nuevo", "en revision", "aceptado"), state="readonly", font=("Arial", 10))
        estilizar_combobox(self.estatusAct)
        self.estatusAct.grid(row=8, column=0, sticky="ew", padx=16, pady=(0, 10), ipady=4)
        self.estatusAct.current(0)

        Label(frame_form, text="ingrese la orden de compra del proyecto", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=9, column=0, sticky="w", padx=16, pady=(4, 2))
        self.ordenCompraAct = Entry(frame_form, width=28)
        estilizar_entry(self.ordenCompraAct)
        self.ordenCompraAct.grid(row=10, column=0, sticky="ew", padx=16, pady=(0, 10), ipady=5)

        # --- BLOQUE DERECHO: Descripción ---
        Label(frame_form, text="ingrese descripcion del proyecto:", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=3, column=1, columnspan=2, sticky="w", padx=16, pady=(4, 2))
        self.descripcionAct = Entry(frame_form, width=40)
        estilizar_entry(self.descripcionAct)
        self.descripcionAct.grid(row=4, column=1, columnspan=2, rowspan=5, sticky="nsew", padx=16, pady=(0, 12), ipady=45)

        cotizacion1 = self.buscarcotizacionPorId(self.id_cot_seleccionado)

        # --- BOTONES ABAJO A LA DERECHA ---
        frame_botones = tk.Frame(frame_form, bg=colores["fondo_principal"])
        frame_botones.grid(row=10, column=1, columnspan=2, sticky="e", padx=16, pady=15)

        crear_boton_redondeado(frame_botones, texto="Borrar", comando=None, ancho=120, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["secundario"], color_hover=colores["secundario_hover"], color_texto=colores["texto_secundario"], color_borde=colores["borde_campo"], bg_padre=colores["fondo_principal"]).pack(side="left", padx=6)
        crear_boton_redondeado(frame_botones, texto="Regresar", comando=self.mostrarCotizacionesView, ancho=120, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["secundario"], color_hover=colores["secundario_hover"], color_texto=colores["texto_primario"], color_borde=colores["borde_campo"], bg_padre=colores["fondo_principal"]).pack(side="left", padx=6)
        crear_boton_redondeado(frame_botones, texto="Actualizar", comando=lambda: self.ejecutarTodoAct(datos, idcl, trabajadores, idTrabajadores, self.estatusAct.get()), ancho=130, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["primario"], color_hover=colores["primario_hover"], color_texto=colores["texto_claro"], bg_padre=colores["fondo_principal"]).pack(side="left", padx=6)

        print(cotizacion1)
        if cotizacion1:
            self.idclienteAct.set(cotizacion1[7])
            self.revisadoAct.set(cotizacion1[3])
            self.registroAct.set_date(cotizacion1[5])
            self.presupuestoAct.delete(0, "end")
            self.presupuestoAct.insert(0, cotizacion1[1])
            self.numEmpleadosAct.delete(0, "end")
            self.numEmpleadosAct.insert(0, cotizacion1[6])
            self.descripcionAct.delete(0, "end")
            self.descripcionAct.insert(0, cotizacion1[8])
            self.estatusAct.set(cotizacion1[2])
            self.ordenCompraAct.delete(0, "end")
            self.ordenCompraAct.insert(0, cotizacion1[4])
        

    def alSeleccionarCotizacion(self, event):
        colores = obtener_colores()
        seleccion = event.widget.selection()
        if seleccion:
            valores = event.widget.item(seleccion[0], "values")
            self.id_cot_seleccionado = valores[0]
            self.btnEditarCot.config(state="normal", bg=colores["primario"], fg=colores["texto_claro"])
            self.btnAgregarMat.config(state="normal", bg=colores["primario"], fg=colores["texto_claro"])
            for fila in self.tabla_mat.get_children():
                self.tabla_mat.delete(fila)
            materiales = self.buscarMaterialesPorId(self.id_cot_seleccionado)
            if materiales:
                for idx, mat in enumerate(materiales):
                    self.tabla_mat.insert("", tk.END, values=mat, tags=("par" if idx % 2 == 0 else "impar",))

    def alSeleccionarMaterial(self, event):
        colores = obtener_colores()
        seleccion = event.widget.selection()
        if seleccion:
            valores = event.widget.item(seleccion[0], "values")
            self.id_mat_seleccionado = valores[0]
            self.btnEditarMat.config(state="normal", bg=colores["primario"], fg=colores["texto_claro"])
    def respuesta_sql(self, respuesta):
        if respuesta:
            messagebox.showinfo(title="::EXITO::", message="accion exitosa")
        else:
            messagebox.showerror(title='VERIFIQUE ', message="Esta accion no pudo realizarse con exito")
    #controladores
    def buscarcotizacionPorId (self,numCot):
        print(numCot)
        cotizacion = cotizacionbd.Cotizaciones.consultarCotId(numCot)
        print(cotizacion)

        dias = cotizacion[5]
        fecha_estimada = date.today() + timedelta(days=dias)

        if cotizacion[4] == None:
            ordencompra = ""
        else :
            ordencompra = cotizacion[4]
        cotizacion_tupla = (cotizacion[0],cotizacion[1], cotizacion[2], cotizacion[3], ordencompra,fecha_estimada, cotizacion[6], cotizacion[7], cotizacion[8])
        print (fecha_estimada)
        return cotizacion_tupla

    def mostrarCotizacionesController (self):
        return cotizacionbd.Cotizaciones.consultarCot()
    
    def buscarMaterialesPorId(self, id):
        materiales = materialesbd.Materiales.consultarId(id)

        if not materiales:
                    return []
        materiales_con_total = []
        for fila in materiales:
            precio_u = float(fila[4])
            cantidad = float(fila[5])
            total = precio_u * cantidad
            fila_formateada = (fila[0], fila[1], fila[2], fila[5], fila[4], total,)
            materiales_con_total.append(fila_formateada)
            print()

        return materiales_con_total


    def consultarClientes (self):
        datos =  cotizacionbd.Cotizaciones.consultarNombres()
        clientes = []
        ids = []
        if not datos:
            return ["sin valores"], []
        for dato in datos:
            clientes.append(f"{dato[0]} {dato[1]}")
            ids.append(dato[0])
        return clientes, ids
    def consultartrabajadores (self):
        datos = cotizacionbd.Cotizaciones.obtenerDatosTrab()
        
        trabajadores = []
        ids = []
        if not datos:
            return ["sin valores"], []

        for dato in datos:
            nombres = f"{dato[0]} {dato[1]} {dato[2]}"
            trabajadores.append(nombres)
            ids.append(dato[0])
        return trabajadores, ids
    def agregarCotizacionController (self,datos,idcl,trabajadores,idTrabajadores):

        for i in range(len(datos)):
            if self.idcliente.get() == datos[i]:
                id = idcl [i]

                break
        for i in range(len(trabajadores)):
            if self.revisado.get() == trabajadores[i]:
                rev = idTrabajadores[i]
                break
        fechaRegi = self.registro.get_date()
        hoy = date.today()
        tiempo = (fechaRegi - hoy).days
        cotizacion1 = cotizacionbd.Cotizaciones(self.presupuesto.get(),"nuevo",rev,None, tiempo, self.numEmpleados.get(),id, self.descripcion.get() )
        respuesta = cotizacion1.insertar()
        self.respuesta_sql(respuesta)
        del cotizacion1

    def editarCotizacionController (self,datos,idcl,trabajadores,idTrabajadores):
        fechaRegi = self.registroAct.get_date()
        hoy = date.today()
        tiempo = (fechaRegi - hoy).days
        for i in range(len(datos)):
            if self.idclienteAct.get() == datos[i]:
                id = idcl [i]

                break
        for i in range(len(trabajadores)):
            if self.revisadoAct.get() == trabajadores[i]:
                rev = idTrabajadores[i]
                break

        #total,estado,revisado,ordenCompra,docOrden,tiempo,trabajadores, id_cliente, descripcion):
        cotizacion1 = cotizacionbd.Cotizaciones(self.presupuestoAct.get(),self.estatusAct.get(),rev,self.ordenCompraAct.get(),tiempo, self.numEmpleadosAct.get(),id, self.descripcionAct.get() )
        respuesta = cotizacion1.actualizar(self.id_cot_seleccionado)
        self.respuesta_sql(respuesta)
        del cotizacion1


        """
                    SELECT
                cot.numCotizacion,
                cot.total,
                cot.estado,
                CONCAT_WS(' ', t.id, t.nombre, t.apellido1) AS revisado_por,
                cot.ordenCompra
                cot.tiempo,
                cot.trabajadores,
                CONCAT_WS(' ', cli.id, cli.nombre) AS cliente,
                cot.descripcion
        """

