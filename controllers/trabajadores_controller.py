from views.views_generales import ViewsGenerales
from controllers import controllers_generales
from tkinter import messagebox
from models import trabajadores_model
class trabajadoresController():
    
    def mostrarTrabajadoresController(self):
        return trabajadores_model.Trabajadores.consultar()
    def agregarTrabajadoresController(self):
        trabajador = trabajadores_model.Trabajadores(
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
        ViewsGenerales.respuesta_sql(respuesta)
        #ViewsGenerales.borrarPantalla(self)
        del trabajador
    def editartrabajadoresController(self):
        trabajador = trabajadores_model.Trabajadores(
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
        ViewsGenerales.respuesta_sql(respuesta)
        del trabajador

    def borrarTrabajadoresController(self):
        respuesta = trabajadores_model.Trabajadores.eliminar(self.id_seleccionado)
        ViewsGenerales.respuesta_sql(respuesta)
    def buscarTrabajadorPorId (self, id):
        return trabajadores_model.Trabajadores.consultarPorID(id)
##esto va en view n lugar de llamar a funcion controller, se manda llamar a otro mudolo.


