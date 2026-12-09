from tkinter import * 
from tkinter import messagebox
import tkinter as tk
from tkinter import ttk 
from tkcalendar import DateEntry
from proyectos import proyectosbd
from datetime import datetime
from estilos import obtener_colores, estilizar_entry, crear_boton_redondeado, estilizar_tabla, estilizar_boton_accion, estilizar_combobox, estilizar_dateentry

class ProyectosMVC():  
    def __init__(self, ventana, funcionMenu, ):
        colores = obtener_colores()
        self.ventana = ventana
        self.crearMenuSuperior = funcionMenu
        self.ventana.configure(bg=colores["fondo_principal"])
        self.ventana.geometry("800x600")
        self.mostrarProyectosView()
        self.terminado = False
    def borrarPantalla(self):
        for widget in self.ventana.winfo_children():
            widget.destroy()
    def ejecutarTodoAct(self):
        respuesta = messagebox.askyesno("advertencia", "seguro que deseas actualizar?")
        if respuesta:
            self.editarProyectosController()
            self.borrarPantalla()
            if self.terminado:
                self.irACobranzasMVC()
            else:
                self.mostrarProyectosView()
        else:
            self.borrarPantalla()
            self.mostrarProyectosView()
    def irACobranzasMVC(self):
        CobranzaMVC(self.ventana, self.crearMenuSuperior)
    def mostrarProyectosView (self):
        colores = obtener_colores()
        self.borrarPantalla()
        self.ventana.configure(bg=colores["fondo_principal"])

        contenedor = tk.Frame(self.ventana, bg=colores["fondo_principal"])
        contenedor.pack(fill="both", expand=True)
        self.crearMenuSuperior(contenedor)

        Label(contenedor, text="PROYECTOS", font=("Arial", 14, "bold"), bg=colores["fondo_principal"], fg=colores["primario"]).pack(anchor="w", padx=12, pady=(10, 4))

        frame_tabla = tk.Frame(contenedor, bg=colores["fondo_campo"], highlightbackground=colores["borde_campo"], highlightthickness=1)
        frame_tabla.pack(fill="both", expand=True, padx=12, pady=6)

        columnas = ("id", "proyecto", "inicio", "estatus", "Dias Retraso", "fecha fin", "Comentarios ")
        tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings")
        estilizar_tabla(tabla)

        # Colores de fila según el estatus del proyecto
        tabla.tag_configure("terminado", background="#71C592", foreground="#071012")
        tabla.tag_configure("en_proceso", background="#EFD26A", foreground="#071012")
        tabla.tag_configure("por_empezar", background="#C44F4F", foreground="#071012")

        datos = self.mostrarProyectosController()

        for col in columnas:
            tabla.heading(col, text=col.strip().upper())
            tabla.column(col, width=90, anchor="center")

        if datos:
            for idx, fila in enumerate(datos):
                estatus_texto = str(fila[3]).strip().lower()
                if estatus_texto == "terminado":
                    tag = "terminado"
                elif estatus_texto in ("en proceso", "proceso"):
                    tag = "en_proceso"
                elif estatus_texto in ("por empezar", "sin empezar", "pendiente"):
                    tag = "por_empezar"
                else:
                    tag = "par" if idx % 2 == 0 else "impar"
                tabla.insert("", tk.END, values=fila, tags=(tag,))

        tabla.pack(side="top", fill="both", expand=True)
        tabla.bind("<<TreeviewSelect>>", self.alSeleccionar)

        frame_botones = tk.Frame(contenedor, bg=colores["fondo_principal"])
        frame_botones.pack(fill="x", padx=12, pady=(4, 12))

        self.ButtonEditar = tk.Button(frame_botones, text="Editar", command=self.editarPtoyectosView)
        estilizar_boton_accion(self.ButtonEditar, color_fondo=colores["secundario"], color_hover=colores["primario_hover"], color_texto=colores["texto_claro"])
        self.ButtonEditar.pack(side="right", padx=5, ipadx=12, ipady=6)
        self.ButtonEditar.config(state=tk.DISABLED)


    def alSeleccionar(self,event):
        colores = obtener_colores()
        seleccion = event.widget.selection()
        if seleccion:
            valores = event.widget.item(seleccion[0], "values")
            self.id_seleccionado = valores[0]
            self.ButtonEditar.config(state="normal")
            self.ButtonEditar.config(state="normal", bg=colores["primario"], fg=colores["texto_claro"])

    def editarPtoyectosView(self):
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

        frame_form.grid_columnconfigure(0, weight=1, minsize=250)
        frame_form.grid_columnconfigure(1, weight=2, minsize=340)

        Label(frame_form, text=f"ID SELECCIONADO: {self.id_seleccionado}", font=("Arial", 12, "bold"), bg=colores["fondo_principal"], fg=colores["primario"]).grid(row=0, column=0, columnspan=2, sticky="w", pady=(12, 10), padx=16)

        # --- COLUMNA IZQUIERDA: Fecha inicio y Fecha final ---
        Label(frame_form, text="fecha inicio", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=1, column=0, sticky="w", pady=(4, 2), padx=16)
        self.fechaInicio = DateEntry(frame_form, selectmode="day", background=colores["primario"], foreground=colores["texto_claro"], bordercolor=colores["borde_campo"], headersbackground=colores["primario"], headersforeground=colores["texto_claro"], normalbackground=colores["fondo_campo"], normalforeground=colores["texto_primario"], font=("Arial", 10))
        estilizar_dateentry(self.fechaInicio)
        self.fechaInicio.grid(row=2, column=0, sticky="ew", pady=(0, 12), padx=16, ipady=4)

        Label(frame_form, text="fecha final", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=3, column=0, sticky="w", pady=(4, 2), padx=16)
        self.fechaFinal = DateEntry(frame_form, selectmode="day", background=colores["primario"], foreground=colores["texto_claro"], bordercolor=colores["borde_campo"], headersbackground=colores["primario"], headersforeground=colores["texto_claro"], normalbackground=colores["fondo_campo"], normalforeground=colores["texto_primario"], font=("Arial", 10))
        estilizar_dateentry(self.fechaFinal)
        self.fechaFinal.grid(row=4, column=0, sticky="ew", pady=(0, 12), padx=16, ipady=4)

        # --- COLUMNA DERECHA: Estatus y Comentarios ---
        Label(frame_form, text="estatus", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=1, column=1, sticky="w", pady=(4, 2), padx=16)
        self.estatusAct = ttk.Combobox(frame_form, values=("por empezar", "en proceso", "terminado"), state="readonly", font=("Arial", 10))
        estilizar_combobox(self.estatusAct)
        self.estatusAct.grid(row=2, column=1, sticky="ew", pady=(0, 12), padx=16, ipady=4)
        self.estatusAct.current(0)

        Label(frame_form, text="comentarios", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=3, column=1, sticky="w", pady=(4, 2), padx=16)
        self.comentarios = Entry(frame_form, width=40)
        estilizar_entry(self.comentarios)
        self.comentarios.grid(row=4, column=1, rowspan=2, sticky="nsew", pady=(0, 12), padx=16, ipady=28)

        # --- BOTONES ABAJO A LA DERECHA ---
        frame_botones = tk.Frame(frame_form, bg=colores["fondo_principal"])
        frame_botones.grid(row=6, column=1, sticky="e", padx=16, pady=15)

        crear_boton_redondeado(frame_botones, texto="Borrar", comando=None, ancho=120, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["secundario"], color_hover=colores["secundario_hover"], color_texto=colores["texto_primario"], color_borde=colores["borde_campo"], bg_padre=colores["fondo_principal"]).pack(side="left", padx=6)
        crear_boton_redondeado(frame_botones, texto="Regresar", comando=self.mostrarProyectosView, ancho=120, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["secundario"], color_hover=colores["secundario_hover"], color_texto=colores["texto_primario"], color_borde=colores["borde_campo"], bg_padre=colores["fondo_principal"]).pack(side="left", padx=6)
        crear_boton_redondeado(frame_botones, texto="Actualizar", comando=self.ejecutarTodoAct, ancho=130, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["primario"], color_hover=colores["primario_hover"], color_texto=colores["texto_claro"], bg_padre=colores["fondo_principal"]).pack(side="left", padx=6)

        datos = self.buscarproyectoPorId(self.id_seleccionado)
        if datos:
            self.fechaInicio.set_date(datos[0])
            self.fechaFinal.set_date(datos[1])
            self.estatusAct.set(datos[2])
            self.comentarios.delete(0, "end")
            self.comentarios.insert(0, datos[3])

#---------------------------- CONTROLADORES-------------------------------#
    def respuesta_sql(self, respuesta):
        if respuesta:
            messagebox.showinfo(title="::EXITO::", message="Accion realizada con exito")
        else:
            messagebox.showerror(title='VERIFIQUE ', message="Esta accion no pudo realizarse con exito")

    def mostrarProyectosController (self):
        datos = proyectosbd.Proyectos.consultar()

    
        proyectos_filtrados = []

        if datos:
            for fila in datos:
                from datetime import date

                if fila[2] is not None:
                    dias_transcurridos = (date.today() - fila[2]).days
                else:
                    dias_transcurridos =  None

                proyecto = (
                    fila[0],  
                    fila[5], 
                    fila[1],  
                    fila[4],  
                    dias_transcurridos,
                    fila[2], 
                    fila[3],  
                )
                proyectos_filtrados.append(proyecto)

        return proyectos_filtrados
    def buscarproyectoPorId(self, proyectoID):
        fila = proyectosbd.Proyectos.consultarPorId(proyectoID)
        # fechaInicio, fechaFinal, estatus, cometarios

        if fila:
            return (
                fila[1],  # fechaInicio
                fila[2],  # fechaFinal
                fila[4],  # estatus
                fila[3],  # cometarios
            )

        return None

    def editarProyectosController(self):
        proyecto1 = proyectosbd.Proyectos(self.fechaInicio.get_date(), self.fechaFinal.get_date(),self.comentarios.get(), self.estatusAct.get(), None,None, None,None, None) 
        respuesta = proyecto1.actualizar(self.id_seleccionado)
        self.respuesta_sql(respuesta)
        print(f"Proyecto actualizado: {self.id_seleccionado}, Estatus: {self.estatusAct.get()}")
        if self.estatusAct.get() == "terminado":
            self.terminado = True
        del proyecto1



class CobranzaMVC():  
    def __init__(self, ventana, funcionMenu, ):
        colores = obtener_colores()
        self.ventana = ventana
        self.crearMenuSuperior = funcionMenu
        self.ventana.geometry("800x600")
        self.ventana.configure(bg=colores["fondo_principal"])
        self.mostrarCobranzaView()
    def borrarPantalla(self):
        for widget in self.ventana.winfo_children():
            widget.destroy()

    def ejecutarTodoAct(self):
        respuesta = messagebox.askyesno("advertencia", "seguro que deseas actualizar?")
        if respuesta:
            self.editarCobranzasController()
            self.borrarPantalla()
            self.mostrarCobranzaView()
        else:
            self.borrarPantalla()
            self.mostrarCobranzaView()
        
    def mostrarCobranzaView (self):
        colores = obtener_colores()
        self.borrarPantalla()
        self.ventana.configure(bg=colores["fondo_principal"])

        contenedor = tk.Frame(self.ventana, bg=colores["fondo_principal"])
        contenedor.pack(fill="both", expand=True)
        self.crearMenuSuperior(contenedor)

        Label(contenedor, text="COBRANZAS", font=("Arial", 14, "bold"), bg=colores["fondo_principal"], fg=colores["primario"]).pack(anchor="w", padx=12, pady=(10, 4))

        frame_tabla = tk.Frame(contenedor, bg=colores["fondo_campo"], highlightbackground=colores["borde_campo"], highlightthickness=1)
        frame_tabla.pack(fill="both", expand=True, padx=12, pady=6)
        #"id", "proyecto", "inicio", "estatus", "Dias Retraso", "fecha fin", "Comentarios 
        columnas = ("Id","proyecto", "Estatus ", "  Cobro", "Fecha Entrega ", "Fecha Pago ", " Total Pago", "Comentarios ")
        tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings")
        estilizar_tabla(tabla)

        tabla.tag_configure("pagado", background="#71C592", foreground="#071012")
        tabla.tag_configure("pendiente", background="#EFD26A", foreground="#071012")
        tabla.tag_configure("sin_pagar", background="#C44F4F", foreground="#071012")

        datos = self.mostrarCobranzasController()

        for col in columnas:
            tabla.heading(col, text=col.strip().upper())
            tabla.column(col, width=90, anchor="center")

        if datos:
            for idx, fila in enumerate(datos):
                cobro_texto = str(fila[3]).strip().lower()
                if cobro_texto == "pagado":
                    tag = "pagado"
                elif cobro_texto == "pendiente":
                    tag = "pendiente"
                elif cobro_texto in ("sin fecha de pago", "sin pagar", "no pagado"):
                    tag = "sin_pagar"
                else:
                    tag = "par" if idx % 2 == 0 else "impar"
                tabla.insert("", tk.END, values=fila, tags=(tag,))

        tabla.pack(side="top", fill="both", expand=True)
        tabla.bind("<<TreeviewSelect>>", self.alSeleccionar)

        frame_botones = tk.Frame(contenedor, bg=colores["fondo_principal"])
        frame_botones.pack(fill="x", padx=12, pady=(4, 12))

        self.ButtonEditar = tk.Button(frame_botones, text="Editar", command=self.editarcobranzasView)
        estilizar_boton_accion(self.ButtonEditar, color_fondo=colores["secundario"], color_hover=colores["primario_hover"],      color_texto=colores["texto_claro"], )
        self.ButtonEditar.pack(side="right", padx=5, ipadx=12, ipady=6)
        self.ButtonEditar.config(state=tk.DISABLED)

    def alSeleccionar(self,event):
        colores = obtener_colores()
        seleccion = event.widget.selection()
        if seleccion:
            valores = event.widget.item(seleccion[0], "values")
            self.id_seleccionado = valores[0]
            self.ButtonEditar.config(state="normal")
            self.ButtonEditar.config(state="normal", bg=colores["primario"], fg=colores["texto_claro"])



    def editarcobranzasView(self):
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

        frame_form.grid_columnconfigure(0, weight=1, minsize=250)
        frame_form.grid_columnconfigure(1, weight=2, minsize=340)

        Label(frame_form, text=f"ID SELECCIONADO: {self.id_seleccionado}", font=("Arial", 12, "bold"), bg=colores["fondo_principal"], fg=colores["primario"]).grid(row=0, column=0, columnspan=2, sticky="w", pady=(12, 10), padx=16)

        # --- COLUMNA IZQUIERDA: Estatus de Cobro, Fecha de Pago y Total ---
        Label(frame_form, text="estatus de Cobro", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=1, column=0, sticky="w", pady=(4, 2), padx=16)
        self.cobro = ttk.Combobox(frame_form, values=("Pagado", "Pendiente", " Sin Pagar"), state="readonly", font=("Arial", 10))
        estilizar_combobox(self.cobro)
        self.cobro.grid(row=2, column=0, sticky="ew", pady=(0, 12), padx=16, ipady=4)
        self.cobro.current(0)

        Label(frame_form, text="fecha de Pago", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=3, column=0, sticky="w", pady=(4, 2), padx=16)
        self.fechaPago = DateEntry(frame_form, selectmode="day", background=colores["primario"], foreground=colores["texto_claro"], bordercolor=colores["borde_campo"], headersbackground=colores["primario"], headersforeground=colores["texto_claro"], normalbackground=colores["fondo_campo"], normalforeground=colores["texto_primario"], font=("Arial", 10))
        estilizar_dateentry(self.fechaPago)
        self.fechaPago.grid(row=4, column=0, sticky="ew", pady=(0, 12), padx=16, ipady=4)

        Label(frame_form, text="total a pagar", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=5, column=0, sticky="w", pady=(4, 2), padx=16)
        self.totalPagar = Entry(frame_form, width=28)
        estilizar_entry(self.totalPagar)
        self.totalPagar.grid(row=6, column=0, sticky="ew", pady=(0, 12), padx=16, ipady=5)

        # --- COLUMNA DERECHA: Fecha de entrega y Comentarios ---
        Label(frame_form, text="fecha de entrega", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=1, column=1, sticky="w", pady=(4, 2), padx=16)
        self.fechaEntrega = DateEntry(frame_form, selectmode="day", background=colores["primario"], foreground=colores["texto_claro"], bordercolor=colores["borde_campo"], headersbackground=colores["primario"], headersforeground=colores["texto_claro"], normalbackground=colores["fondo_campo"], normalforeground=colores["texto_primario"], font=("Arial", 10))
        estilizar_dateentry(self.fechaEntrega)
        self.fechaEntrega.grid(row=2, column=1, sticky="ew", pady=(0, 12), padx=16, ipady=4)

        Label(frame_form, text="comentarios", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).grid(row=3, column=1, sticky="w", pady=(4, 2), padx=16)
        self.comentarios = Entry(frame_form, width=40)
        estilizar_entry(self.comentarios)
        self.comentarios.grid(row=4, column=1, rowspan=3, sticky="nsew", pady=(0, 12), padx=16, ipady=35)

        # --- BOTONES ABAJO A LA DERECHA ---
        frame_botones = tk.Frame(frame_form, bg=colores["fondo_principal"])
        frame_botones.grid(row=7, column=1, sticky="e", padx=16, pady=15)

        crear_boton_redondeado(frame_botones, texto="Borrar", comando=None, ancho=120, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["secundario"], color_hover=colores["secundario_hover"], color_texto=colores["texto_primario"], color_borde=colores["borde_campo"], bg_padre=colores["fondo_principal"]).pack(side="left", padx=6)
        crear_boton_redondeado(frame_botones, texto="Regresar", comando=self.mostrarCobranzaView, ancho=120, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["secundario"], color_hover=colores["secundario_hover"], color_texto=colores["texto_primario"], color_borde=colores["borde_campo"], bg_padre=colores["fondo_principal"]).pack(side="left", padx=6)
        crear_boton_redondeado(frame_botones, texto="Actualizar", comando=self.ejecutarTodoAct, ancho=130, alto=36, radio=10, sombra=True, color_sombra=colores["borde_campo"], offset_sombra=(0, 2), color_fondo=colores["primario"], color_hover=colores["primario_hover"], color_texto=colores["texto_claro"], bg_padre=colores["fondo_principal"]).pack(side="left", padx=6)

        datos = self.buscarCobranzaPorId(self.id_seleccionado)
        if datos:
            self.cobro.set(datos[0])
            self.fechaEntrega.set_date(datos[1])
            self.fechaPago.set_date(datos[2])
            self.totalPagar.delete(0, "end")
            self.totalPagar.insert(0, datos[3])
            self.comentarios.delete(0, "end")
            self.comentarios.insert(0, datos[4])

###-----------------------------------------------------CONTROLADORES------------------------------------------

    def mostrarCobranzasController(self):
        datos = proyectosbd.Proyectos.consultar2()
        # "  Cobro", "Fecha Entrega ", "Fecha Pago "," Total Pago", "Comentarios ")
        proyectos_filtrados = []

        if datos:
            for fila in datos:
                ("Id", "Estatus ", "  Cobro", "Fecha Entrega ", "Fecha Pago "," Total Pago", "Comentarios ")
                proyecto = (fila[0],fila[5], fila[4], fila[6], fila[7], fila[8], fila[9], fila[3])
                proyectos_filtrados.append(proyecto)
        return proyectos_filtrados


    def buscarCobranzaPorId(self,proyectoID):
        fila = proyectosbd.Proyectos.consultarPorId(proyectoID)
        if fila:
            return ( fila[6], fila[7], fila[8], fila[8], fila[3])
        return None

    def editarCobranzasController(self):
    
        cobranza1 = proyectosbd.Proyectos(None, None,self.comentarios.get(),None, None, self.cobro.get(),self.fechaEntrega.get_date() ,self.fechaPago.get_date(), self.totalPagar.get()) 
        respuesta = cobranza1.actualizarCob(self.id_seleccionado)
        self.respuesta_sql(respuesta)
        del cobranza1
    def respuesta_sql(self, respuesta):
        if respuesta:
            messagebox.showinfo(title="::EXITO::", message="Accion realizada con exito")
        else:
            messagebox.showerror(title='VERIFIQUE ', message="Esta accion no pudo realizarse con exito")




   
