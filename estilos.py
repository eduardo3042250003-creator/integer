from tkinter import * 
import tkinter as tk
from tkinter import ttk

def obtener_colores():
    return {
        "fondo_principal": "#EDF6F8",
        "fondo_campo": "#EEF2F6",
        "texto_primario": "#071012",
        "texto_secundario": "#071012",
        "texto_claro": "#FFFFFF",
        "primario": "#0761CA",
        "primario_hover": "#D4DDE9",
        "secundario": "#4DA6B8",
        "secundario_hover": "#D4DDE9",
        "borde_campo": "#CBD5E1",
        "borde_enfoque": "#4DA6B8",
        "terciario": "#61BED0",
    }


def estilizar_entry(entry):
    colores = obtener_colores()
    entry.configure(bg=colores["fondo_campo"], fg=colores["texto_primario"], insertbackground=colores["primario"], relief="flat", highlightthickness=1, highlightbackground=colores["borde_campo"], highlightcolor=colores["borde_enfoque"],
    font=("Arial", 10))


def crear_boton_redondeado(parent, texto, comando=None, ancho=220, alto=42, radio=12, sombra=True,color_sombra=None, offset_sombra=(0, 3), color_fondo=None, color_hover=None, color_texto=None, color_borde=None, fuente=("Arial", 10, "bold"), bg_padre=None):

    colores = obtener_colores()
    bg_padre = bg_padre or colores["fondo_principal"]
    color_fondo = color_fondo or colores["primario"]
    color_hover = color_hover or colores["primario_hover"]
    color_texto = color_texto or colores["texto_claro"]
    color_borde = color_borde or color_fondo
    color_sombra = color_sombra or "#CBD5E1"

    dx, dy = offset_sombra if sombra else (0, 0)
    margen_x = 2 + abs(dx)
    margen_y = 2 + abs(dy)

    estado = {"actual": color_fondo, "presionado": False}

    canvas = tk.Canvas(parent, width=ancho + margen_x * 2, height=alto + margen_y * 2, bg=bg_padre, highlightthickness=0, bd=0, cursor="hand2")

    def puntos_rect_redondeado(x1, y1, x2, y2, r):
        r = max(0, min(r, (x2 - x1) / 2, (y2 - y1) / 2))
        return [
            x1 + r, y1,
            x2 - r, y1,
            x2, y1,
            x2, y1 + r,
            x2, y2 - r,
            x2, y2,
            x2 - r, y2,
            x1 + r, y2,
            x1, y2,
            x1, y2 - r,
            x1, y1 + r,
            x1, y1,
        ]

    def dibujar():
        canvas.delete("all")
        x1 = margen_x
        y1 = margen_y
        x2 = x1 + ancho
        y2 = y1 + alto

     
        desp_y = 2 if estado["presionado"] else 0
        s_dx = dx // 2 if estado["presionado"] else dx
        s_dy = max(1, dy // 2) if estado["presionado"] else dy

        if sombra:
            canvas.create_polygon(puntos_rect_redondeado(x1 + s_dx, y1 + s_dy, x2 + s_dx, y2 + s_dy, radio), smooth=True, fill=color_sombra, outline=color_sombra, width=1)

        canvas.create_polygon(puntos_rect_redondeado(x1, y1 + desp_y, x2, y2 + desp_y, radio), smooth=True, fill=estado["actual"], outline=color_borde, width=1)

        canvas.create_text((x1 + x2) / 2, (y1 + y2) / 2 + desp_y, text=texto, fill=color_texto, font=fuente)

    def al_entrar(_evento):
        estado["actual"] = color_hover
        dibujar()

    def al_salir(_evento):
        estado["actual"] = color_fondo
        estado["presionado"] = False
        dibujar()

    def al_presionar(_evento):
        estado["presionado"] = True
        dibujar()

    def al_soltar(_evento):
        fue_presionado = estado["presionado"]
        estado["presionado"] = False
        dibujar()
        if fue_presionado and callable(comando):
            comando()

    dibujar()
    canvas.bind("<Enter>", al_entrar)
    canvas.bind("<Leave>", al_salir)
    canvas.bind("<ButtonPress-1>", al_presionar)
    canvas.bind("<ButtonRelease-1>", al_soltar)

    return canvas

def estilizar_boton_menu(boton, color_fondo=None, color_hover=None, color_texto=None, borde=0, relief="flat", fuente=("Arial", 10, "bold")):

    colores = obtener_colores()
    fondo = color_fondo or colores["primario"]
    hover = color_hover or colores["primario_hover"]
    texto = color_texto or colores["texto_claro"]

    boton.configure(bg=fondo, fg=texto, activebackground=hover, activeforeground=texto,relief=relief, bd=borde, font=fuente, cursor="hand2",)

    boton.bind("<Enter>", lambda _e: boton.configure(bg=hover))
    boton.bind("<Leave>", lambda _e: boton.configure(bg=fondo))

def estilizar_tabla(tabla, altura_fila=26, alto_encabezado=32):
    colores = obtener_colores()
    estilo = ttk.Style()
    try:
        estilo.theme_use("clam")
    except tk.TclError:
        pass

    estilo.configure("Clientes.Treeview", background=colores["fondo_campo"], foreground=colores["texto_primario"], fieldbackground=colores["fondo_campo"], bordercolor=colores["borde_campo"], lightcolor=colores["borde_campo"], darkcolor=colores["borde_campo"], rowheight=altura_fila, font=("Arial", 9))

    estilo.configure("Clientes.Treeview.Heading", background=colores["primario"],  foreground=colores["texto_claro"], relief="flat", font=("Arial", 9, "bold"))

    estilo.map("Clientes.Treeview.Heading", background=[("active", colores["primario_hover"])],)

    estilo.map("Clientes.Treeview", background=[("selected", colores["terciario"])], foreground=[("selected", colores["texto_claro"])])

    tabla.configure(style="Clientes.Treeview")
    tabla.tag_configure("par", background=colores["fondo_campo"])
    tabla.tag_configure("impar", background=colores["fondo_principal"])
    _ = alto_encabezado


def estilizar_boton_accion(boton, color_fondo=None, color_hover=None, color_texto=None, fuente=("Arial", 9, "bold")):

    colores = obtener_colores()
    fondo = color_fondo or colores["primario"]
    hover = color_hover or colores["primario_hover"]
    texto = color_texto or colores["texto_claro"]

    boton.configure(bg=fondo, fg=texto, activebackground=hover, activeforeground=texto, relief="flat", bd=0, font=fuente, cursor="hand2")

    boton.bind("<Enter>", lambda _e: boton.configure(bg=hover))
    boton.bind("<Leave>", lambda _e: boton.configure(bg=fondo))

def estilizar_combobox(combobox, nombre_estilo="App.TCombobox"):
    """Aplica los colores de la paleta a un ttk.Combobox."""
    colores = obtener_colores()
    estilo = ttk.Style()
    try:
        estilo.theme_use("clam")
    except tk.TclError:
        pass

    estilo.configure(nombre_estilo, fieldbackground=colores["fondo_campo"], background=colores["primario"], foreground=colores["texto_primario"], arrowcolor=colores["texto_claro"], bordercolor=colores["borde_campo"], lightcolor=colores["borde_campo"], darkcolor=colores["borde_campo"], selectbackground=colores["primario_hover"], selectforeground=colores["texto_claro"], padding=4)

    estilo.map( nombre_estilo, fieldbackground=[("readonly", colores["fondo_campo"]), ("disabled", colores["secundario"])], background=[("active", colores["primario_hover"]), ("readonly", colores["primario"])], foreground=[("readonly", colores["texto_primario"]), ("disabled", colores["texto_secundario"])], arrowcolor=[("active", colores["texto_claro"]), ("readonly", colores["texto_claro"])])

    combobox.configure(style=nombre_estilo)

def estilizar_dateentry(date_entry):
    colores = obtener_colores()
    estilo = ttk.Style()
    try:
        estilo.theme_use("clam")
    except tk.TclError:
        pass

    estilo.configure(
        "App.DateEntry",
        fieldbackground=colores["fondo_campo"],
        background=colores["primario"],
        foreground=colores["texto_primario"],
        arrowcolor=colores["texto_claro"],
        bordercolor=colores["borde_campo"],
        lightcolor=colores["borde_campo"],
        darkcolor=colores["borde_campo"],
        padding=4,
    )
    estilo.map(
        "App.DateEntry",
        fieldbackground=[("readonly", colores["fondo_campo"])],
        background=[("active", colores["primario_hover"]), ("readonly", colores["primario"])],
        foreground=[("readonly", colores["texto_primario"])],
        arrowcolor=[("active", colores["texto_claro"]), ("readonly", colores["texto_claro"])],
    )

  
    estilo.configure(
        "App.DateEntry.TButton",
        background=colores["primario"],
        foreground=colores["texto_claro"],
        arrowcolor=colores["texto_claro"],
        bordercolor=colores["borde_campo"],
        lightcolor=colores["primario"],
        darkcolor=colores["primario"],
    )
    estilo.map(
        "App.DateEntry.TButton",
        background=[("active", colores["primario_hover"]), ("pressed", colores["primario_hover"])],
    )

    date_entry.configure(
        style="App.DateEntry",
        background=colores["primario"],
        foreground=colores["texto_claro"],
        bordercolor=colores["borde_campo"],
        headersbackground=colores["primario"],
        headersforeground=colores["texto_claro"],
        normalbackground=colores["fondo_campo"],
        normalforeground=colores["texto_primario"],
    )

    for hijo in date_entry.winfo_children():
        clase = hijo.winfo_class()
        if clase in ("TButton", "Button", "Menubutton"):
            try:
                hijo.configure(style="App.DateEntry.TButton")
            except tk.TclError:
                pass
            try:
                hijo.configure(bg=colores["primario"], fg=colores["texto_claro"])
            except tk.TclError:
                pass
        elif clase in ("Entry", "TEntry"):
            try:
                hijo.configure(
                    fieldbackground=colores["fondo_campo"],
                    foreground=colores["texto_primario"],
                )
            except tk.TclError:
                pass