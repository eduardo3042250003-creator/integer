from views.views_generales import ViewsGenerales
from controllers import controllers_generales
from tkinter import messagebox

class trabajadoresController():


    def ejecutarTodoIns(self):
        campos = [self.nombre, self.apellidoP, self.apellidoM, self.username, self.password, self.puesto, self.telefono, self.email, self.estatus, self.registro]
        camposNumericos = [self.telefono.get()]
        ##Validar campos vacios antes de ejecutar la insercion
        campos_validos = controllers_generales.ControllersGenerales.verificar_campos_vacios_view(campos)
        campos_numericos_validos = controllers_generales.ControllersGenerales.verificar_campos_numericos(camposNumericos)
        if campos_validos:
            if campos_numericos_validos:
                self.agregarTrabajadoresController()
                self.borrarPantalla()
                self.agregarTrabajadoresView()
            else:
                ViewsGenerales.mensaje_error_numeros_numericos()
    def ejecutarTodobor(self):
        respuesta = messagebox.askyesno("advertencia", "seguro que deseas borrar?")
        if respuesta:
            self.borrarTrabajadoresController()
            self.borrarPantalla()
            self.mostrarTrabajadoresView()
        else:
            self.borrarPantalla()
            self.editarTrabajadoresView()