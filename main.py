from clientes import *
from clientes.clientes import ClientesMVC
from cotizaciones import cotizacionbd
from cotizaciones.cotizacion import CotizacionesMVC
from materiales import materialesbd
from proyectos import proyectosbd
from trabajadores import trabajadoresbd
from trabajadores.trabajadores import TrabajadoresMVC
from materiales.materilaes import MaterialesMVC
from proyectos.proyectos import ProyectosMVC, CobranzaMVC
import tkinter as tk
from tkinter import Tk,Label,Entry,Button
from tkinter import messagebox, ttk
import conexionbd
from estilos import obtener_colores, estilizar_entry, crear_boton_redondeado, estilizar_boton_menu
class Login:
    ROLES_ADMIN = {"supervisor sistemas", "administrador principal"}

    def loginController(self):
        user_ingresado = self.username.get().strip()
        pass_ingresada = self.password.get()

        credenciales = trabajadoresbd.Trabajadores.validarLogin(user_ingresado, pass_ingresada)

        for credencial in credenciales:
            bd_user, bd_pass, bd_puesto, bd_estatus = credencial
            if bd_user == user_ingresado and bd_pass == pass_ingresada and bd_estatus == "activo":
                puesto_limpio = (bd_puesto or "").strip().lower()
                rol_asignado = "ing.Admin" if puesto_limpio in self.ROLES_ADMIN else "trabajadores"

                conexionbd.conectar(rol_asignado)
                self.rol_actual = rol_asignado
                self.usuario_actual = bd_user
                return True

        conexionbd.conectar("trabajadores")
        return False
class App(Login):
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("sistema paesa")
        self.ventana.geometry("400x400")
        self.rol_actual = "trabajadores"
        self.usuario_actual = None
        self.loginView()


    def loginView(self):
        colores = obtener_colores()
        self.ventana.configure(bg=colores["fondo_principal"])

        contenedor = tk.Frame(self.ventana, bg=colores["fondo_principal"])
        contenedor.pack(expand=True)

        Label(contenedor, text="LOGIN", font=("Arial", 28, "bold"), bg=colores["fondo_principal"], fg=colores["texto_primario"]).pack(pady=(5, 18))

        bloque_campos = tk.Frame(contenedor, bg=colores["fondo_principal"], width=230)
        bloque_campos.pack()

        Label(bloque_campos, text="USERNAME", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w")

        self.username = Entry(bloque_campos, width=28)
        estilizar_entry(self.username)
        self.username.focus()
        self.username.pack(pady=(4, 12), ipady=6)

        Label(bloque_campos, text="PASSWORD", font=("Arial", 9, "bold"), bg=colores["fondo_principal"], fg=colores["texto_secundario"]).pack(anchor="w")

        self.password = Entry(bloque_campos, width=28, show="*")
        estilizar_entry(self.password)
        self.password.pack(pady=(4, 18), ipady=6)

        crear_boton_redondeado(contenedor, texto="Validar", comando=self.login2, ancho=220, alto=38, radio=10, color_fondo=colores["primario"], color_hover=colores["primario_hover"], color_texto=colores["texto_claro"], bg_padre=colores["fondo_principal"]).pack(pady=(0, 8))

        crear_boton_redondeado(contenedor, texto="Salir", comando=self.ventana.quit, ancho=220, alto=36, radio=10, color_fondo=colores["secundario"], color_hover=colores["secundario_hover"], color_texto=colores["texto_primario"], color_borde=colores["borde_campo"], bg_padre=colores["fondo_principal"]).pack()
        
    def login2(self):
        respuesta = self.loginController()
        if respuesta:
            self.borrarPantalla()
            self.main()
        else:
            messagebox.showerror(title="ERROR", message="USUARIO O CONTRASEÑA INCORRECTOS")
            self.borrarPantalla()
            self.loginView()
    def main(self):
        colores = obtener_colores()
        self.ventana.geometry("800x600")
        self.ventana.configure(bg=colores["fondo_principal"])
        self.borrarPantalla()

        self.barra = tk.Scrollbar(self.ventana)
        self.barra.pack(fill="y", side="right")

        contenedor_main = tk.Frame(self.ventana, bg=colores["fondo_principal"])
        contenedor_main.pack(fill="both", expand=True)

        self.crear_menu_superior(contenedor_main)

        centro = tk.Frame(contenedor_main, bg=colores["fondo_principal"])
        centro.pack(expand=True)

        Label(centro,text="PAESA", font=("Arial", 42, "bold"), bg=colores["fondo_principal"],fg=colores["primario"],).pack()
             
    def borrarPantalla(self):
        for widget in self.ventana.winfo_children():
            widget.destroy()
    def cerrarSesion(self):
        colores = obtener_colores()
        respuesta = messagebox.askyesno("advertencia", "seguro que deseas cerrar sesión?")
        if respuesta:
            self.borrarPantalla()
            self.ventana.state("zoomed")
            self.ventana.configure(bg=colores["fondo_principal"])
            self.loginView()
        else:
            self.main()

    def crear_menu_superior(self, contenedor):
        colores = obtener_colores()

        barra_superior = tk.Frame(contenedor, height=38, bg=colores["primario"])
        barra_superior.pack(fill="x")
        barra_superior.pack_propagate(False)

        btn_logout = tk.Button(barra_superior, text="Cerrar sesión", command=self.cerrarSesion)
        estilizar_boton_menu(
            btn_logout,
            color_fondo=colores["primario"],
            color_hover=colores["secundario_hover"],
            color_texto=colores["texto_primario"],
            fuente=("Arial", 9, "bold"),
        )
        btn_logout.pack(side="right", padx=(6, 12), pady=5, ipadx=8)

        btn_trabajadores = tk.Button(barra_superior, text="Trabajadores", command=self.irATrabajadores)
        estilizar_boton_menu(btn_trabajadores, color_fondo=colores["primario"], color_hover=colores["borde_campo"], color_texto=colores["texto_claro"], fuente=("Arial", 9, "bold"))
        btn_trabajadores.pack(side="right", padx=5, pady=5, ipadx=8)

        btn_home = tk.Button(barra_superior, text="Home", command=self.main)
        estilizar_boton_menu(btn_home, color_fondo=colores["primario"], color_hover=colores["borde_campo"], color_texto=colores["texto_claro"], fuente=("Arial", 9, "bold"))
        btn_home.pack(side="right", padx=5, pady=5, ipadx=8)

        menu = tk.Frame(contenedor, height=48, bg=colores["primario"])
        menu.pack(fill="x")
        menu.pack_propagate(False)
        opciones = ["Cotizaciones", "Validacion", "Proyectos", "Cobranzas", "Clientes"]

        for i in range(len(opciones)):
            menu.grid_columnconfigure(i, weight=1)

        for i, texto in enumerate(opciones):
            if texto == "Clientes":
                accion = self.irAClientes
            elif texto == "Cotizaciones":
                accion = self.irACotizacionMVC
            elif texto == "Validacion":
                accion = self.irAValidacionMVC
            elif texto == "Proyectos":
                accion = self.irAproyectosMVC
            elif texto == "Cobranzas":
                accion = self.irACobranzasMVC
            else:
                accion = lambda t=texto: print(f"Módulo de {t} en construcción")

            btn = tk.Button(menu, text=texto, command=accion)
            estilizar_boton_menu(btn, color_fondo=colores["primario"], color_hover=colores["primario_hover"], color_texto=colores["texto_claro"], borde=1, relief="flat", fuente=("Arial", 10, "bold"))
            btn.configure(highlightbackground=colores["borde_enfoque"])
            btn.grid(row=0, column=i, sticky="nsew", padx=1, pady=2)

        menu.grid_rowconfigure(0, weight=1)
    def irAClientes(self):
        ClientesMVC(self.ventana, self.crear_menu_superior)
    def irATrabajadores(self):
        TrabajadoresMVC(self.ventana, self.crear_menu_superior)
    def irACotizacionMVC(self):
        CotizacionesMVC(self.ventana, self.crear_menu_superior)
    def irAValidacionMVC(self):
        MaterialesMVC(self.ventana, self.crear_menu_superior, None, "validar", None)
    def irAproyectosMVC(self):
        ProyectosMVC(self.ventana, self.crear_menu_superior)
    def irACobranzasMVC(self):
        CobranzaMVC(self.ventana, self.crear_menu_superior)
    def  irALogin(self):
        Login()
if __name__ == "__main__":
    ventana = Tk()
    app = App(ventana)
    ventana.mainloop()  





