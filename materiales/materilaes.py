from tkinter import * 
from tkinter import messagebox
import tkinter as tk
from tkinter import ttk 
from clientes import clientesbd
from tkcalendar import DateEntry
from cotizaciones import cotizacionbd
from estilos import crear_boton_redondeado, estilizar_entry, estilizar_tabla, obtener_colores, estilizar_combobox
from materiales import materialesbd
class MaterialesMVC():
    def __init__(self, ventana, funcionMenu, cotizacion, tipo, id_mat):
        colores = obtener_colores()
        self.ventana = ventana
        self.crearMenuSuperior = funcionMenu
        self.tipo = tipo
        self.ventana.geometry("800x600")
        self.ventana.configure(bg=colores["fondo_principal"])
        self.cotizacion = cotizacion
        self.id_mat = id_mat
        if self.tipo == "agregar":
            self.agregarMaterialesView()
        elif self.tipo == "editar":
            self.editarMaterialesView()
        elif self.tipo == "validar":
            self.mostrarValidacionesview()
        

    def borrarPantalla(self):
        for widget in self.ventana.winfo_children():
            widget.destroy()
    def regresarACotizaciones(self):
        from cotizaciones.cotizacion import CotizacionesMVC
        CotizacionesMVC(self.ventana, self.crearMenuSuperior)
    def ejecutarTodoIns(self):
        self.agregarMaterialesController()
        self.regresarACotizaciones()

    
    def ejecutarTodobor(self):
        respuesta = messagebox.askyesno("advertencia", "seguro que deseas actualizar?")
        if respuesta:
            self.editarMaterialesController()
            self.borrarPantalla()
            self.regresarACotizaciones()
        else:
            self.borrarPantalla()
            self.regresarACotizaciones()
    def ejecutarTodoAct(self):
        respuesta = messagebox.askyesno("advertencia", "seguro que deseas actualizar?")
        if respuesta:
            self.editarMaterialesController()
            self.borrarPantalla()
            self.regresarACotizaciones()
        else:
            self.borrarPantalla()
            self.regresarACotizaciones()

    def mostrarValidacionesview(self):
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

        datos = self.consultarCotID()
        Label(frame_izq, text="VALIDACIÓN DE COTIZACIÓN", font=("Arial", 13, "bold"), bg=colores["fondo_principal"], fg=colores["primario"]).pack(anchor="w", pady=(4, 8))
        Label(frame_izq, text="ingrese el id de la cotzacion", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(2, 4), padx=6)
        self.idCot = ttk.Combobox(frame_izq, values=datos, state="readonly", font=("Arial", 10))
        estilizar_combobox(self.idCot)
        self.idCot.pack(fill="x", pady=(0, 10), padx=6, ipady=4)

        framesBtnIzq = tk.Frame(frame_izq, bg=colores["fondo_principal"])
        framesBtnIzq.pack(fill="x", pady=8, padx=6)

        crear_boton_redondeado(framesBtnIzq, texto="Aplicar", comando=self.aplicarCot, ancho=120, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["primario"], color_hover=colores["primario_hover"], color_texto=colores["texto_claro"], bg_padre=colores["fondo_principal"]).pack(side="right", padx=5)

        self.btnaprobar = tk.Button(
            framesBtnIzq,
            text="Aprobar",
            command=self.aprobarCot,
            bg=colores["secundario"],
            fg=colores["texto_primario"],
            disabledforeground=colores["texto_secundario"],
            activebackground=colores["primario_hover"],
            activeforeground=colores["texto_claro"],
            relief="flat",
            bd=0,
            font=("Arial", 9, "bold"),
            cursor="hand2",
        )
        self.btnaprobar.pack(side="left", padx=5, ipadx=14, ipady=7)
        self.btnaprobar.config(state=DISABLED)


#---------------------------------- MATRIALES DERECHA--------------------------------
        frame_der = tk.Frame(frame_principal, bg=colores["fondo_principal"])
        frame_der.grid(row=0, column=1, sticky="nsew", padx=(8, 0))

        Label(frame_der, text="MATERIALES", font=("Arial", 13, "bold"), bg=colores["fondo_principal"], fg=colores["primario"]).pack(anchor="w", pady=(4, 8))

        frame_tabla_mat = tk.Frame(frame_der, bg=colores["fondo_campo"], highlightbackground=colores["borde_campo"], highlightthickness=1)
        frame_tabla_mat.pack(fill="both", expand=True, pady=4)

        columnas_mat = ("ID", "Material", "Descrip.", "Can.", "Prec", "Total", "estatus")
        self.tabla_mat = ttk.Treeview(frame_tabla_mat, columns=columnas_mat, show="headings")
        estilizar_tabla(self.tabla_mat)

        for col in columnas_mat:
            self.tabla_mat.heading(col, text=col.upper())
            self.tabla_mat.column(col, width=48, minwidth=38, anchor="center", stretch=True)

        self.tabla_mat.pack(side="top", fill="both", expand=True)
        self.tabla_mat.bind("<<TreeviewSelect>>", self.alSeleccionaraplicar)

        frame_botones_mat = tk.Frame(frame_der, bg=colores["fondo_principal"])
        frame_botones_mat.pack(fill="x", pady=8)

        crear_boton_redondeado(frame_botones_mat, texto="Comprar", comando=self.cambiarEstatus, ancho=125, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["primario"], color_hover=colores["primario_hover"], color_texto=colores["texto_claro"], bg_padre=colores["fondo_principal"]).pack(side="right", padx=5)
        



    def aplicarCot(self):
        colores = obtener_colores()
        self.btnaprobar.config(state=tk.NORMAL, bg=colores["primario"], fg=colores["texto_claro"])

        filas = self.materialesPorCotizacion(self.idCot.get())
        print(filas)
        for fila in self.tabla_mat.get_children():
            self.tabla_mat.delete(fila)
        if filas:
            for idx, item in enumerate(filas):
                self.tabla_mat.insert("", tk.END, values=item, tags=("par" if idx % 2 == 0 else "impar",))
        

    def alSeleccionaraplicar(self, event):
        seleccion = event.widget.selection()
        if seleccion:
            valores = event.widget.item(seleccion[0], "values")
            self.id_mat_seleccionado = valores[0]
            self.btnCambiarEstatus.config(state="normal")


    def aprobarCot(self):
        pregunta = messagebox.askyesno("advertencia", "seguro que deseas aprobar?")
        if pregunta:
            self.cambiarEstatusCot (self.idCot.get())
            from proyectos.proyectos import ProyectosMVC
                    
            ProyectosMVC(self.ventana, self.crearMenuSuperior)
        else:
            self.mostrarValidacionesview()    

    def agregarMaterialesView (self):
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

        Label(frame_form, text="DATOS DE LOS MATERIALES", font=("Arial", 13, "bold"), bg=colores["fondo_principal"], fg=colores["primario"]).pack(anchor="w", padx=16, pady=(12, 8))

        Label(frame_form, text="ingrese el nombre del material", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(4, 2), padx=16)
        self.nombre = Entry(frame_form, width=40)
        estilizar_entry(self.nombre)
        self.nombre.focus()
        self.nombre.pack(fill="x", pady=(0, 8), padx=16, ipady=5)

        Label(frame_form, text="ingrese la descripción del material", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(4, 2), padx=16)
        self.descripcion = Entry(frame_form, width=40)
        estilizar_entry(self.descripcion)
        self.descripcion.pack(fill="x", pady=(0, 8), padx=16, ipady=5)

        Label(frame_form, text="medida:", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(4, 2), padx=16)
        self.medida = Entry(frame_form, width=40)
        estilizar_entry(self.medida)
        self.medida.pack(fill="x", pady=(0, 8), padx=16, ipady=5)

        Label(frame_form, text="ingrese el precio del material", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(4, 2), padx=16)
        self.precio = Entry(frame_form, width=40)
        estilizar_entry(self.precio)
        self.precio.pack(fill="x", pady=(0, 8), padx=16, ipady=5)

        Label(frame_form, text="ingrese la cantidad del material", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(4, 2), padx=16)
        self.cantidad = Entry(frame_form, width=40)
        estilizar_entry(self.cantidad)
        self.cantidad.pack(fill="x", pady=(0, 10), padx=16, ipady=5)

        frame_botones = tk.Frame(frame_form, bg=colores["fondo_principal"])
        frame_botones.pack(pady=15)

        crear_boton_redondeado(frame_botones, texto="Agregar", comando=self.ejecutarTodoIns, ancho=130, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["primario"], color_hover=colores["primario_hover"], color_texto=colores["texto_claro"], bg_padre=colores["fondo_principal"]).pack(side="left", padx=6)
        crear_boton_redondeado(frame_botones, texto="Regresar", comando=self.regresarACotizaciones, ancho=130, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["secundario"], color_hover=colores["secundario_hover"], color_texto=colores["texto_primario"], color_borde=colores["borde_campo"], bg_padre=colores["fondo_principal"]).pack(side="left", padx=6)


        #_---------------------------- metodo editar --------------------------------
    def editarMaterialesView (self):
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

        Label(frame_form, text="EDITAR MATERIAL", font=("Arial", 13, "bold"), bg=colores["fondo_principal"], fg=colores["primario"]).pack(anchor="w", padx=16, pady=(12, 8))

        Label(frame_form, text="nombre", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(4, 2), padx=16)
        self.nombreAct = Entry(frame_form, width=40)
        estilizar_entry(self.nombreAct)
        self.nombreAct.pack(fill="x", pady=(0, 8), padx=16, ipady=5)

        Label(frame_form, text="descripcion", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(4, 2), padx=16)
        self.descripcionAct = Entry(frame_form, width=40)
        estilizar_entry(self.descripcionAct)
        self.descripcionAct.pack(fill="x", pady=(0, 8), padx=16, ipady=5)

        Label(frame_form, text="medida", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(4, 2), padx=16)
        self.medidaAct = Entry(frame_form, width=40)
        estilizar_entry(self.medidaAct)
        self.medidaAct.pack(fill="x", pady=(0, 8), padx=16, ipady=5)

        Label(frame_form, text="precio", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(4, 2), padx=16)
        self.precioAct = Entry(frame_form, width=40)
        estilizar_entry(self.precioAct)
        self.precioAct.pack(fill="x", pady=(0, 8), padx=16, ipady=5)

        Label(frame_form, text="cantidad", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w", pady=(4, 2), padx=16)
        self.cantidadAct = Entry(frame_form, width=40)
        estilizar_entry(self.cantidadAct)
        self.cantidadAct.pack(fill="x", pady=(0, 10), padx=16, ipady=5)

        frame_botones = tk.Frame(frame_form, bg=colores["fondo_principal"])
        frame_botones.pack(pady=15)

        crear_boton_redondeado(frame_botones, texto="Borrar", comando=self.ejecutarTodobor, ancho=120, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["secundario"], color_hover=colores["secundario_hover"], color_texto=colores["texto_primario"], color_borde=colores["borde_campo"], bg_padre=colores["fondo_principal"]).pack(side="left", padx=6)
        crear_boton_redondeado(frame_botones, texto="Actualizar", comando=self.ejecutarTodoAct, ancho=130, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["primario"], color_hover=colores["primario_hover"], color_texto=colores["texto_claro"], bg_padre=colores["fondo_principal"]).pack(side="left", padx=6)
        crear_boton_redondeado(frame_botones, texto="Regresar", comando=self.regresarACotizaciones, ancho=120, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["secundario"], color_hover=colores["secundario_hover"], color_texto=colores["texto_primario"], color_borde=colores["borde_campo"], bg_padre=colores["fondo_principal"]).pack(side="left", padx=6)
        material = self.buscarMaterialesPorId(self.id_mat)
        if material:
          self.nombreAct.delete(0, "end")
          self.nombreAct.insert(0, material[1])
          self.descripcionAct.delete(0, "end")
          self.descripcionAct.insert(0, material[2])
          self.medidaAct.delete(0, "end")
          self.medidaAct.insert(0, material[3])
          self.precioAct.delete(0, "end")
          self.precioAct.insert(0, material[4])
          self.cantidadAct.delete(0, "end")
          self.cantidadAct.insert(0, material[5])
    



    def respuesta_sql(self, respuesta):
        if respuesta:
            messagebox.showinfo(title="::EXITO::", message="Accion exitosa")
        else:
            messagebox.showerror(title='VERIFIQUE ', message="Esta accion no pudo realizarse con exito")

        #controladores


    def agregarMaterialesController(self):
        
        nombre = self.nombre.get()
        descripcion = self.descripcion.get()
        medida = self.medida.get()
        precio = self.precio.get()
        cantidad = self.cantidad.get()
        cotizacion = self.cotizacion

        comprado = 0
        materiales = (nombre, descripcion, medida, precio, cantidad,comprado, cotizacion)

        if nombre and descripcion and medida and precio and cantidad is not None:
            materiales = materialesbd.Materiales(*materiales)
            respuesta = materiales.insertar()
            
        else:
            respuesta = False
        self.respuesta_sql(respuesta)
        del materiales
    def buscarMaterialesPorId (self, id_mat):  
        material = materialesbd.Materiales.consultarPorID(id_mat)
        return material

    def materialesPorCotizacion(self, id_cot):
        material = materialesbd.Materiales.matID(id_cot)
        lista = []

        if not material:
            return lista

        for fila in material:
            if fila[6] == 0:
                estatus = "No comprado"
            elif fila[6] == 1:
                estatus = "comprado"
            
            lista.append((fila[0], fila[1], fila[2], fila[3],fila[4],fila[5],estatus,))
        return lista
    def editarMaterialesController (self):
        material1 = materialesbd.Materiales(self.nombreAct.get(), self.descripcionAct.get(), self.medidaAct.get(), self.precioAct.get(), self.cantidadAct.get(), "", "")
        respuesta = material1.actualizar(self.id_mat)
        self.respuesta_sql(respuesta)
        del material1


    def consultarCotID (self):
        return materialesbd.Materiales.consultarCotId()

    def cambiarEstatus (self):
        #id_mat_seleccionado
        
        respuesta =  materialesbd.Materiales.marcarAceptada(self.id_mat_seleccionado)
        self.respuesta_sql(respuesta)
        filas = self.materialesPorCotizacion(self.idCot.get())
        print(filas)
        for fila in self.tabla_mat.get_children():
            self.tabla_mat.delete(fila)
        if filas:
            for item in filas:
                self.tabla_mat.insert("", tk.END, values=item)

    def cambiarEstatusCot (self, idCotizacion):
        respuesta = materialesbd.Materiales.cambiarAprobado(idCotizacion)
        self.respuesta_sql(respuesta)

            