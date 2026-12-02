from models import clientes_model as clientesbd
from views.views_generales import ViewsGenerales
class ClientesController:
    def mostrarClientesController(self):
        return clientesbd.Clientes.consultar()

    def agregarClientesController(self):
        cliente1 = clientesbd.Clientes(
            self.nombre.get(), self.telefono.get(), self.email.get(), 
            self.calle.get(), self.numero.get(), self.colonia.get(), 
            self.rfc.get(), self.registro.get(), self.estatus.get()
        )
        respuesta = cliente1.insertar()
        ViewsGenerales.respuesta_sql(respuesta)
        del cliente1
        
    def editarClientesController(self):
        cliente1 = clientesbd.Clientes(
            self.nombreAct.get(), self.telefonoAct.get(), self.emailAct.get(), 
            self.calleAct.get(), self.numeroAct.get(), self.coloniaAct.get(), 
            self.rfcAct.get(), self.registroAct.get(), self.estatusAct.get()
        )
        respuesta = cliente1.actualizar(self.id_seleccionado)
        ViewsGenerales.respuesta_sql(respuesta)
        del cliente1    
        
    def borrarClientesController(self, cliente_id):
        respuesta = clientesbd.Clientes.eliminar(self.id_seleccionado)
        self.respuesta_sql(respuesta)
    def buscarClientePorId(self, cliente_id):
        cliente = clientesbd.Clientes.consultarPorID(cliente_id)
        return cliente
