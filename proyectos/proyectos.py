from tkinter import * 
from tkinter import messagebox
import tkinter as tk
from tkinter import ttk 
from tkcalendar import DateEntry
from proyectos import proyectosbd

class ProyectosMVC():  
    def __init__(self, ventana, funcionMenu, ):
        self.ventana = ventana
        self.crearMenuSuperior = funcionMenu
        self.ventana.geometry("800x600")
        self.mostrarProyectosView()
    def borrarPantalla(self):
        for widget in self.ventana.winfo_children():
            widget.destroy()
    def ejecutarTodoAct(self):
        respuesta = messagebox.askyesno("advertencia", "seguro que deseas actualizar?")
        if respuesta:
            self.editarProyectosController()
            self.borrarPantalla()
            self.mostrarProyectosView()
        else:
            self.borrarPantalla()
            self.mostrarProyectosView()
    
    def mostrarProyectosView (self):
        self.borrarPantalla()
        contenedor = tk.Frame(self.ventana)
        contenedor.pack(fill="both", expand=True)
        self.crearMenuSuperior(contenedor)
        Label(contenedor, text="proyectos").pack(anchor="w", padx=10, pady=5)
        frame_tabla = tk.Frame(contenedor)
        frame_tabla.pack(fill="both", expand=True, padx=10, pady=5)
        columnas = ("id", "proyecto", "inicio", "estatus", "Dias Retraso","fecha fin", "Comentarios ")
        tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings")
        datos = self.mostrarProyectosController()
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
        self.ButtonEditar = Button(frame_botones, text="Editar", command=self.editarPtoyectosView)
        self.ButtonEditar.pack(side="right", padx=5)
        self.ButtonEditar.config(state=tk.DISABLED)


    def alSeleccionar(self,event):
        seleccion = event.widget.selection()
        if seleccion:
            valores = event.widget.item(seleccion[0], "values")
            self.id_seleccionado = valores[0]
            self.ButtonEditar.config(state="normal")

    def editarPtoyectosView (self):
        self.borrarPantalla()
        contenedor = tk.Frame(self.ventana)
        contenedor.pack(fill="both", expand=True)
        self.crearMenuSuperior(contenedor)
        canvas = tk.Canvas(contenedor)
        barra = tk.Scrollbar(contenedor, orient="vertical", command=canvas.yview)
        frame_form = tk.Frame(canvas)
        frame_form.bind("<Configure>",lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=frame_form, anchor="nw")
        canvas.configure(yscrollcommand=barra.set)
        canvas.pack(side="left", fill="both", expand=True)
        barra.pack(side="right", fill="y")
        Label(frame_form, text=f"id seleccionado {self.id_seleccionado}").pack(anchor="w", pady=2, padx=10)
        Label(frame_form, text="fecha inicio").pack(anchor="w", pady=2, padx=10)
        self.fechaInicio = DateEntry(frame_form, selectmode='day')
        self.fechaInicio.pack(fill="x", pady=2, padx=10)
        Label(frame_form, text="fecha final").pack(anchor="w", pady=2, padx=10)
        self.fechaFinal = DateEntry(frame_form, selectmode='day')
        self.fechaFinal.pack(fill="x", pady=2, padx=10)
        Label(frame_form, text="estatus").pack(anchor="w", pady=2, padx=10)
        datos_estatus = ("por empezar", "en proceso", "terminado" )
        self.estatusAct = ttk.Combobox(frame_form, values=datos_estatus, state="readonly")
        self.estatusAct.pack(fill="x", pady=2, padx=10)
        self.estatusAct.current(0) 
        Label(frame_form, text="comentarios").pack(anchor="w", pady=2, padx=10)
        self.comentarios = Entry(frame_form, width=40)
        self.comentarios.pack(fill="x", pady=2, padx=10)
        frame_botones = tk.Frame(frame_form)
        frame_botones.pack(pady=15)
        Button(frame_botones, text='borrar', command=None).pack(side="left", padx=5)
        Button(frame_botones, text='Actualizar', command=self.ejecutarTodoAct).pack(side="left", padx=5)
        Button(frame_botones, text='Regresar', command=self.mostrarProyectosView).pack(side="left", padx=5) 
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
            messagebox.showinfo(title="::EXITO::", message="Accion como yo ...exitosa")
        else:
            messagebox.showerror(title='VERIFIQUE ', message="Esta accion no pudo realizarse con exito")

    def mostrarProyectosController (self):
        datos = proyectosbd.Proyectos.consultar()
        # id, ordenProyecto, fechaInicio, estatus, totalPagar, fechaFinal, cometarios
        proyectos_filtrados = []

        if datos:
            for fila in datos:
                proyecto = (
                    fila[0],  
                    fila[5], 
                    fila[1],  
                    fila[4],  
                    fila[9],  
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
        del proyecto1



class CobranzaMVC():  
    def __init__(self, ventana, funcionMenu, ):
        self.ventana = ventana
        self.crearMenuSuperior = funcionMenu
        self.ventana.geometry("800x600")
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
        self.borrarPantalla()
        contenedor = tk.Frame(self.ventana)
        contenedor.pack(fill="both", expand=True)
        self.crearMenuSuperior(contenedor)
        Label(contenedor, text="Cobranzas").pack(anchor="w", padx=10, pady=5)
        frame_tabla = tk.Frame(contenedor)
        frame_tabla.pack(fill="both", expand=True, padx=10, pady=5)
        columnas = ("Id", "Estatus ", "  Cobro", "Fecha Entrega ", "Fecha Pago "," Total Pago", "Comentarios ")
        tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings")
        datos = self.mostrarCobranzasController()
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
        self.ButtonEditar = Button(frame_botones, text="Editar", command=self.editarcobranzasView)
        self.ButtonEditar.pack(side="right", padx=5)
        self.ButtonEditar.config(state=tk.DISABLED)


    def alSeleccionar(self,event):
        seleccion = event.widget.selection()
        if seleccion:
            valores = event.widget.item(seleccion[0], "values")
            self.id_seleccionado = valores[0]
            self.ButtonEditar.config(state="normal")


    def editarcobranzasView (self):
            self.borrarPantalla()
            contenedor = tk.Frame(self.ventana)
            contenedor.pack(fill="both", expand=True)
            self.crearMenuSuperior(contenedor)
            canvas = tk.Canvas(contenedor)
            barra = tk.Scrollbar(contenedor, orient="vertical", command=canvas.yview)
            frame_form = tk.Frame(canvas)
            frame_form.bind("<Configure>",lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
            canvas.create_window((0, 0), window=frame_form, anchor="nw")
            canvas.configure(yscrollcommand=barra.set)
            canvas.pack(side="left", fill="both", expand=True)
            barra.pack(side="right", fill="y")
            Label(frame_form, text=f"id seleccionado {self.id_seleccionado}").pack(anchor="w", pady=2, padx=10)
            Label(frame_form, text="estatus de Cobro").pack(anchor="w", pady=2, padx=10)
            datos_estatus = ("Pagado", "Pendiente", " Sin Pagar" )
            self.cobro = ttk.Combobox(frame_form, values=datos_estatus, state="readonly")
            self.cobro.pack(fill="x", pady=2, padx=10)
            self.cobro.current(0) 
            Label(frame_form, text="fecha de entrega").pack(anchor="w", pady=2, padx=10)
            self.fechaEntrega = DateEntry(frame_form, selectmode='day')
            self.fechaEntrega.pack(fill="x", pady=2, padx=10)
            Label(frame_form, text="fecha de Pago").pack(anchor="w", pady=2, padx=10)
            self.fechaPago = DateEntry(frame_form, selectmode='day')
            self.fechaPago.pack(fill="x", pady=2, padx=10)
            Label(frame_form, text="total a pagar").pack(anchor="w", pady=2, padx=10)
            self.totalPagar = Entry(frame_form, width=40)
            self.totalPagar.pack(fill="x", pady=2, padx=10)
            Label(frame_form, text="comentarios").pack(anchor="w", pady=2, padx=10)
            self.comentarios = Entry(frame_form, width=40)
            self.comentarios.pack(fill="x", pady=2, padx=10)
            frame_botones = tk.Frame(frame_form)
            frame_botones.pack(pady=15)
            Button(frame_botones, text='borrar', command=None).pack(side="left", padx=5)
            Button(frame_botones, text='Actualizar', command=self.ejecutarTodoAct).pack(side="left", padx=5)
            Button(frame_botones, text='Regresar', command=self.mostrarCobranzaView).pack(side="left", padx=5) 
            datos = self.buscarCobranzaPorId(self.id_seleccionado)
            print (datos)
            if datos:
                
                self.cobro.set(datos[0])
                self.fechaEntrega.set_date(datos[1])
                self.fechaPago.set_date(datos[2])
                self.totalPagar.delete(0, "end")
                self.totalPagar.insert(0,datos[3])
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
                proyecto = (fila[0], fila[4], fila[6], fila[7], fila[8], fila[9], fila[3])
                proyectos_filtrados.append(proyecto)
        return proyectos_filtrados


    def buscarCobranzaPorId(self,proyectoID):
        fila = proyectosbd.Proyectos.consultarPorId(proyectoID)
        print(fila)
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
            messagebox.showinfo(title="::EXITO::", message="Accion como yo ...exitosa")
        else:
            messagebox.showerror(title='VERIFIQUE ', message="Esta accion no pudo realizarse con exito")




   
