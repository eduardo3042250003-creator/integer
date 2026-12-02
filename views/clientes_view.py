from tkinter import *
from tkinter import messagebox,ttk
import tkinter as tk

from tkcalendar import DateEntry
from controllers import controllers_generales, clientes_controller
from views.views_generales import ViewsGenerales
class ClientesView():
    def __init__(self, ventana, funcionMenu):
        self.ventana = ventana
        self.crearMenuSuperior = funcionMenu
        self.ventana.geometry("800x600")
        self.mostrarClientesView()
    
    def ejecutarTodoIns(self):
        campos = [self.nombre, self.telefono, self.email, self.calle, self.numero, self.colonia, self.rfc, self.registro, self.estatus,]
        camposNumericos = [self.telefono.get()]
        ##Validar campos vacios antes de ejecutar la insercion
        campos_validos = controllers_generales.ControllersGenerales.verificar_campos_vacios_view(campos)
        campos_numericos_validos = controllers_generales.ControllersGenerales.verificar_campos_numericos(camposNumericos)
        if campos_validos:
            if campos_numericos_validos:
                clientes_controller.ClientesController.agregarClientesController(self)
                ViewsGenerales.borrarPantalla(self)
                self.agregarClientesView()
            else:
                ViewsGenerales.mensaje_error_numeros_numericos()
    def ejecutarTodoAct(self):
        respuesta = messagebox.askyesno("advertencia", "seguro que deseas actualizar?")
        if respuesta:
            clientes_controller.ClientesController.editarClientesController(self)
            ViewsGenerales.borrarPantalla(self)
            self.mostrarClientesView()
        else:
            ViewsGenerales.borrarPantalla(self)
            self.editarClientesView()
            
    def ejecutarTodobor(self):
        respuesta = messagebox.askyesno("advertencia", "seguro que deseas actualizar?")
        if respuesta:
            clientes_controller.ClientesController.borrarClientesController(self)
            ViewsGenerales.borrarPantalla(self)
            self.mostrarClientesView()
        else:
            ViewsGenerales.borrarPantalla(self)
            self.editarClientesView()

    def mostrarClientesView(self):
        ViewsGenerales.borrarPantalla(self)
        contenedor = tk.Frame(self.ventana)
        contenedor.pack(fill="both", expand=True)
        self.crearMenuSuperior(contenedor)
        
        Label(contenedor, text="clientes").pack(anchor="w", padx=10, pady=5)
        
        frame_tabla = tk.Frame(contenedor)
        frame_tabla.pack(fill="both", expand=True, padx=10, pady=5)
        
        columnas = ("id", "nombre", "telefono", "email", "calle", "numero","colonia", "RFC", "registro", "Estatus")
        tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings")
        datos = clientes_controller.ClientesController.mostrarClientesController(self)
        
        for col in columnas:
            tabla.heading(col, text=col)
            tabla.column(col, width=80)
            
        if datos:
            for cliente in datos:
                tabla.insert("", tk.END, values=cliente)
                
        tabla.pack(side="top", fill="both", expand=True)
        tabla.bind("<<TreeviewSelect>>", self.alSeleccionar)
        
        frame_botones = tk.Frame(contenedor)
        frame_botones.pack(fill="x", padx=10, pady=10)
        Button(frame_botones, text="agregar", command=self.agregarClientesView).pack(side="right", padx=5)
        self.ButtonEditar = Button(frame_botones, text="Editar", command=self.editarClientesView)
        self.ButtonEditar.pack(side="right", padx=5)
        self.ButtonEditar.config(state=tk.DISABLED)

    def alSeleccionar(self,event):
            seleccion = event.widget.selection()
            if seleccion:
                valores = event.widget.item(seleccion[0], "values")
                self.id_seleccionado = valores[0]
                self.ButtonEditar.config(state="normal")

    def agregarClientesView(self):
        ViewsGenerales.borrarPantalla(self)
        contenedor = tk.Frame(self.ventana)
        contenedor.pack(fill="both", expand=True)
        self.crearMenuSuperior(contenedor)

        # --- CONFIGURACIÓN DEL SCROLL ---
        canvas = tk.Canvas(contenedor)
        barra = tk.Scrollbar(contenedor, orient="vertical", command=canvas.yview)
        
        frame_form = tk.Frame(canvas)
        frame_form.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=frame_form, anchor="nw")
        canvas.configure(yscrollcommand=barra.set)

        canvas.pack(side="left", fill="both", expand=True)
        barra.pack(side="right", fill="y")
        # ---------------------------------

        Label(frame_form, text="DATOS DEL CLIENTE", font=("Arial", 11, "bold")).pack(pady=5)
        Label(frame_form, text="ingrese el nombre del cliente").pack(anchor="w", pady=2, padx=10)
        self.nombre = Entry(frame_form, width=40)
        ViewsGenerales.agregar_placeholder(self.nombre, "Ej. Empresa S.A. de C.V.")
        self.nombre.pack(fill="x", pady=2, padx=10)
        
        Label(frame_form, text="ingrese el telefono del cliente").pack(anchor="w", pady=2, padx=10)
        self.telefono = Entry(frame_form, width=40)
        ViewsGenerales.agregar_placeholder(self.telefono, "Ej. 55-1234-5678")
        self.telefono.pack(fill="x", pady=2, padx=10)
        
        Label(frame_form, text="ingrese el email del cliente").pack(anchor="w", pady=2, padx=10)
        self.email = Entry(frame_form, width=40)
        ViewsGenerales.agregar_placeholder(self.email, "Ej. info@empresita.com")
        self.email.pack(fill="x", pady=2, padx=10)
        
        Label(frame_form, text="calle:").pack(anchor="w", pady=2, padx=10)
        self.calle = Entry(frame_form, width=40)
        ViewsGenerales.agregar_placeholder(self.calle, "Ej. Calle 1")
        self.calle.pack(fill="x", pady=2, padx=10)
        
        Label(frame_form, text="numero").pack(anchor="w", pady=2, padx=10)
        self.numero = Entry(frame_form, width=40)
        ViewsGenerales.agregar_placeholder(self.numero, "Ej. 123")
        self.numero.pack(fill="x", pady=2, padx=10)
        
        Label(frame_form, text="colonia").pack(anchor="w", pady=2, padx=10)
        self.colonia = Entry(frame_form, width=40)
        ViewsGenerales.agregar_placeholder(self.colonia, "Ej. Centro")
        self.colonia.pack(fill="x", pady=2, padx=10)
        
        Label(frame_form, text="ingrese la RFC del cliente").pack(anchor="w", pady=2, padx=10)
        self.rfc = Entry(frame_form, width=40)
        ViewsGenerales.agregar_placeholder(self.rfc, "Ej. RFC123456789")
        self.rfc.pack(fill="x", pady=2, padx=10)       
        
        Label(frame_form, text="ingrese la fecha de registro del cliente").pack(anchor="w", pady=2, padx=10)
        self.registro = DateEntry(frame_form, selectmode='day')
        self.registro.pack(fill="x", pady=2, padx=10)
        
        Label(frame_form, text="ingrese el estatus del cliente").pack(anchor="w", pady=2, padx=10)
        datos = ("activo", "inactivo")
        self.estatus = ttk.Combobox(frame_form, values=datos, state="readonly")
        self.estatus.pack(fill="x", pady=2, padx=10)
        self.estatus.current(0)      
        
        frame_botones = tk.Frame(frame_form)
        frame_botones.pack(pady=15)

##botones para agregar y regresar
        
        Button(frame_botones, text='agregar', command=self.ejecutarTodoIns).pack(side="left", padx=5)
        Button(frame_botones, text='::Regresar::', command=self.mostrarClientesView).pack(side="left", padx=5)

    def editarClientesView(self):
        ViewsGenerales.borrarPantalla(self)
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
        Label(frame_form, text="nombre").pack(anchor="w", pady=2, padx=10)
        self.nombreAct = Entry(frame_form, width=40)
        ViewsGenerales.agregar_placeholder(self.nombreAct, "Ej. Empresa S.A. de C.V.")
        self.nombreAct.pack(fill="x", pady=2, padx=10)
        
        Label(frame_form, text="telefono").pack(anchor="w", pady=2, padx=10)
        self.telefonoAct = Entry(frame_form, width=40)
        ViewsGenerales.agregar_placeholder(self.telefonoAct, "Ej. 55-1234-5678")
        self.telefonoAct.pack(fill="x", pady=2, padx=10)
        
        Label(frame_form, text="email").pack(anchor="w", pady=2, padx=10)
        self.emailAct = Entry(frame_form, width=40)
        ViewsGenerales.agregar_placeholder(self.emailAct, "Ej. info@empresita.com")
        self.emailAct.pack(fill="x", pady=2, padx=10)
        
        Label(frame_form, text="calle:").pack(anchor="w", pady=2, padx=10)
        self.calleAct = Entry(frame_form, width=40)
        ViewsGenerales.agregar_placeholder(self.calleAct, "Ej. Calle 1")
        self.calleAct.pack(fill="x", pady=2, padx=10)
        
        Label(frame_form, text="numero").pack(anchor="w", pady=2, padx=10)
        self.numeroAct = Entry(frame_form, width=40)
        ViewsGenerales.agregar_placeholder(self.numeroAct, "Ej. 123")
        self.numeroAct.pack(fill="x", pady=2, padx=10)
        
        Label(frame_form, text="colonia").pack(anchor="w", pady=2, padx=10)
        self.coloniaAct = Entry(frame_form, width=40)
        ViewsGenerales.agregar_placeholder(self.coloniaAct, "Ej. Colonia Centro")
        self.coloniaAct.pack(fill="x", pady=2, padx=10)
        
        Label(frame_form, text="RFC").pack(anchor="w", pady=2, padx=10)
        self.rfcAct = Entry(frame_form, width=40)
        ViewsGenerales.agregar_placeholder(self.rfcAct, "Ej. RFC")
        self.rfcAct.pack(fill="x", pady=2, padx=10)
        
        Label(frame_form, text="ingrese la fecha de registro del cliente").pack(anchor="w", pady=2, padx=10)
        self.registroAct = DateEntry(frame_form, selectmode='day')
        self.registroAct.pack(fill="x", pady=2, padx=10)
        
        Label(frame_form, text="ingrese el estatus del cliente").pack(anchor="w", pady=2, padx=10)
        datos_estatus = ("activo", "inactivo")
        self.estatusAct = ttk.Combobox(frame_form, values=datos_estatus, state="readonly")
        self.estatusAct.pack(fill="x", pady=2, padx=10)
        self.estatusAct.current(0)  
        
        frame_botones = tk.Frame(frame_form)
        frame_botones.pack(pady=15)
        Button(frame_botones, text='Borrar', command=self.ejecutarTodobor).pack(side="left", padx=5)
        Button(frame_botones, text='Actualizar', command=self.ejecutarTodoAct).pack(side="left", padx=5)
        Button(frame_botones, text='Regresar', command=self.mostrarClientesView).pack(side="left", padx=5)
    
    
        cliente = clientes_controller.ClientesController.buscarClientePorId(self,self.id_seleccionado)
        if cliente:
            ViewsGenerales.establecer_valor(self.nombreAct, cliente[1])
            ViewsGenerales.establecer_valor(self.telefonoAct, cliente[2])
            ViewsGenerales.establecer_valor(self.emailAct, cliente[3])
            ViewsGenerales.establecer_valor(self.calleAct, cliente[4])
            ViewsGenerales.establecer_valor(self.numeroAct, cliente[5])
            ViewsGenerales.establecer_valor(self.coloniaAct, cliente[6])
            ViewsGenerales.establecer_valor(self.rfcAct, cliente[7])
            self.registroAct.set_date(cliente[8])  
            self.estatusAct.set(cliente[9])

            
