import conexionbd


def _obtener_bd():
    """Devuelve (conexion, cursor) activos desde el módulo conexionbd."""
    if conexionbd.conexion is None or not conexionbd.conexion.is_connected():
        rol = getattr(conexionbd, "rol_actual", "trabajadores")
        conexionbd.conectar(rol)

    if conexionbd.conexion is not None and conexionbd.conexion.is_connected():
        cursor_activo = conexionbd.conexion.cursor(buffered=True)
        conexionbd.cursor = cursor_activo
        return conexionbd.conexion, cursor_activo

    raise RuntimeError("No hay conexión activa con la base de datos.")


class Proyectos:
    def __init__(
        self,
        fechaInico,
        fechaFinal,
        cometarios,
        estatus,
        ordenProyectos,
        estatusCob,
        fechaEntrega,
        fechapago,
        totalPgar,
    ):
        self._fechaInico = fechaInico
        self._fechaFinal = fechaFinal
        self._cometarios = cometarios
        self._estatus = estatus
        self._ordenProyectos = ordenProyectos
        self._estatusCob = estatusCob
        self._fechaEntrega = fechaEntrega
        self._fechapago = fechapago
        self._totalPgar = totalPgar

    def insertar(self):
        cur = None
        try:
            conn, cur = _obtener_bd()
            sql = "INSERT INTO proyectos VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"
            valores = (
                self._fechaInico,
                self._fechaFinal,
                self._cometarios,
                self._estatus,
                self._ordenProyectos,
                self._estatusCob,
                self._fechaEntrega,
                self._fechapago,
                self._totalPgar,
            )
            cur.execute(sql, valores)
            conn.commit()
            return True
        except Exception as e:
            print(f"Error detallado en SQL: {e}")
            return False
        finally:
            if cur is not None:
                cur.close()

    @staticmethod
    def consultar():
        cur = None
        try:
            _, cur = _obtener_bd()
            sql = "select * from proyectos"
            cur.execute(sql)
            return cur.fetchall()
        except Exception as e:
            print(f"Error detallado en SQL: {e}")
            return []
        finally:
            if cur is not None:
                cur.close()

    @staticmethod
    def consultar2():
        cur = None
        try:
            _, cur = _obtener_bd()
            sql = "select * from proyectos where estatus = 'terminado'"
            cur.execute(sql)
            return cur.fetchall()
        except Exception as e:
            print(f"Error detallado en SQL: {e}")
            return []
        finally:
            if cur is not None:
                cur.close()

    @staticmethod
    def consultarPorId(id: int):
        cur = None
        try:
            _, cur = _obtener_bd()
            sql = "select * from proyectos where id = %s"
            valores = (id,)
            cur.execute(sql, valores)
            return cur.fetchone()
        except Exception as e:
            print(f"Error detallado en SQL: {e}")
            return None
        finally:
            if cur is not None:
                cur.close()

    @staticmethod
    def eliminar(id: int):
        cur = None
        try:
            conn, cur = _obtener_bd()
            sql = "delete from proyectos where id = %s"
            valores = (id,)
            cur.execute(sql, valores)
            conn.commit()
            return True
        except Exception as e:
            print(f"Error al eliminar proyecto: {e}")
            return False
        finally:
            if cur is not None:
                cur.close()

    def actualizar(self, id):
        cur = None
        try:
            conn, cur = _obtener_bd()
            sql = """
                UPDATE proyectos
                SET fechaInicio = %s, fechaFinal = %s, cometarios = %s, estatus = %s
                WHERE id = %s
            """
            valores = (self._fechaInico, self._fechaFinal, self._cometarios, self._estatus, id, )
            cur.execute(sql, valores)
            conn.commit()
            return True
        except Exception as e:
            print(f"Error al actualizar: {e}")
            return False
        finally:
            if cur is not None:
                cur.close()

    def actualizarCob(self, id):
        cur = None
        try:
            conn, cur = _obtener_bd()
            sql = """
                UPDATE proyectos
                SET estatusCob = %s, fechaEntreg = %s, fechaPago = %s, cometarios = %s, totalPagar = %s
                WHERE id = %s
            """
            valores = (
                self._estatusCob,
                self._fechaEntrega,
                self._fechapago,
                self._cometarios,
                self._totalPgar,
                id,
            )
            print(valores)
            cur.execute(sql, valores)
            conn.commit()
            return True
        except Exception as e:
            print(f"Error al actualizar: {e}")
            return False
        finally:
            if cur is not None:
                cur.close()
    @property
    def fechaInicio(self):
        return self._fechaInico
    #set 
    @fechaInicio.setter
    def nombre (self,fechaInicio):
        self._fechaInicio = fechaInicio 
    @property
    def fechaFinal(self):
        return self._fechaFinal
    #set 
    @fechaInicio.setter
    def nombre (self,fechaFinal):
        self._fechaFinal = fechaFinal
    @property
    def cometarios(self):
        return self._cometarios
    #set 
    @cometarios.setter
    def cometarios (self,cometarios):
        self._cometarios = cometarios 
    @property
    def estatus(self):
        return self._estatus
    #set 
    @estatus.setter
    def estatus (self,estatus):
        self._estatus = estatus
    @property
    def ordenProyecto (self):
        return self._ordenProyecto
    @ordenProyecto.setter
    def ordenProyecto (self, ordenProyecto):
        self._ordenProyecto = ordenProyecto
    @property
    def estatusCob (self):
        return self._estatusCob
    @estatusCob.setter
    def estatusCob (self, estatusCob):
        self._estatusCob = estatusCob
    @property
    def fechaEntrega (self):
        return self._fechaEntrega
    @fechaEntrega.setter
    def fechaEntrega (self, fechaEntrega):
        self._fechaEntrega = fechaEntrega
    @property
    def fechaPago (self):
        return self._fechaPago
    @fechaPago.setter
    def fechaPago (self, fechaPago):
        self._fechaPago = fechaPago
    @property
    def totalPagar (self):
        return self._totalPagar
    @totalPagar.setter
    def totalPagar (self, totalPagar):
        self._totalPagar = totalPagar
    @property
    def totalPagar (self):
        return self._totalPagar
    @totalPagar.setter
    def totalPagar (self, totalPagar):
        self._totalPagar = totalPagar


 