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
        self.ventana.geometry("400x300")
        self.rol_actual = "trabajadores"
        self.usuario_actual = None
        self.loginView()
    def loginView(self):
        Label(self.ventana, text="login", font=("Arial", 36)).pack(pady=10)
        Label(self.ventana, text="USERNAME:").pack(pady=10)
        self.username = Entry(self.ventana)
        self.username.focus()
        self.username.pack(pady=5)
        Label(self.ventana, text="PASSWORD").pack(pady=10)
        self.password = Entry(self.ventana, show="*")
        self.password.pack(pady=5)

        Button(self.ventana, text="validar", command=self.login2).pack(pady=5)
        Button(self.ventana, text="salir", command=self.ventana.quit).pack(pady=5)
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
        self.borrarPantalla()
        self.ventana.geometry("400x300")
        self.ventana.configure(bg=colores["fondo_principal"])
        self.loginView()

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





