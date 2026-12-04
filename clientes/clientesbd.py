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


class Clientes:
    def __init__(
        self,
        nombre,
        telefono,
        email,
        direccion,
        numDireccion,
        colonia,
        rfc,
        fechaRegistro,
        estatus,
    ):
        self._nombre = nombre
        self._telefono = telefono
        self._email = email
        self._direccion = direccion
        self._numDireccion = numDireccion
        self._colonia = colonia
        self._rfc = rfc
        self._fechaRegistro = fechaRegistro
        self._estatus = estatus

    def insertar(self):
        cur = None
        try:
            conn, cur = _obtener_bd()
            sql = "INSERT INTO clientes VALUES (null, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
            valores = (
                self._nombre,
                self._telefono,
                self._email,
                self._direccion,
                self._numDireccion,
                self._colonia,
                self._rfc,
                self._fechaRegistro,
                self._estatus,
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
    def consultarPorID(id: int):
        cur = None
        try:
            _, cur = _obtener_bd()
            sql = "select * from clientes where id = %s"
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
    def consultarId():
        cur = None
        try:
            _, cur = _obtener_bd()
            cur.execute("select id from clientes")
            return cur.fetchall()
        except Exception as e:
            print(f"Error detallado en SQL: {e}")
            return []
        finally:
            if cur is not None:
                cur.close()

    @staticmethod
    def consultar():
        cur = None
        try:
            _, cur = _obtener_bd()
            sql = "select * from clientes"
            cur.execute(sql)
            return cur.fetchall()
        except Exception as e:
            print(f"Error detallado en SQL: {e}")
            return []
        finally:
            if cur is not None:
                cur.close()

    @staticmethod
    def eliminar(id: int):
        cur = None
        try:
            conn, cur = _obtener_bd()
            sql = "delete from clientes where id = %s"
            valores = (id,)
            cur.execute(sql, valores)
            conn.commit()
            return True
        except Exception as e:
            print(f"Error al eliminar cliente: {e}")
            return False
        finally:
            if cur is not None:
                cur.close()

    def actualizar(self, id):
        cur = None
        try:
            conn, cur = _obtener_bd()
            sql = """
                UPDATE clientes
                SET nombre = %s, telefono = %s, email = %s, direccion = %s,
                    numDireccion = %s, colonia = %s, rfc = %s, fechaRegistro = %s, estatus = %s
                WHERE id = %s
            """
            valores = (
                self._nombre,
                self._telefono,
                self._email,
                self._direccion,
                self._numDireccion,
                self._colonia,
                self._rfc,
                self._fechaRegistro,
                self._estatus,
                id,
            )
            cur.execute(sql, valores)
            conn.commit()
            return True
        except Exception as e:
            print(f"Error al actualizar: {e}")
            return False
        finally:
            if cur is not None:
                cur.close()

    def cambiarEstatus(self, id, newEstatus):
        cur = None
        try:
            conn, cur = _obtener_bd()
            sql = "UPDATE clientes SET estatus = %s WHERE id = %s"
            valores = (newEstatus, id)
            cur.execute(sql, valores)
            conn.commit()
            return True
        except Exception as e:
            print(f"Error al cambiar estatus: {e}")
            return False
        finally:
            if cur is not None:
                cur.close()
    @property
    def nombre(self):
        return self._nombre
    @property
    def telefono (self):
        return self._telefono
    @property
    def email(self):
        return self._email
    @property
    def direccion (self):
        return self._direccion
    @property
    def numDireccion(self):
        return self._numDireccion
    @property
    def colonia(self):
        return self._colonia
    @property
    def rfc (self):
        return self._rfc
    @property
    def fechaRegistro (self):
        return self._fechaRegistro
    @property
    def estatus(self):
        return self._estatus
    #set 
    @nombre.setter
    def nombre (self,nombre):
        self._nombre = nombre
    @telefono.setter
    def telefono (self,telefono):
        self._telefono = telefono
    @email.setter
    def email (self, email):
        self._email = email
    @direccion.setter
    def direccion(self,direccion):
        self._direccion = direccion
    @numDireccion.setter
    def numDireccion(self, numDireccion):
        self._numDireccion
    @colonia.setter
    def colonia(self, colonia):
        self._colonia = colonia
    @rfc.setter
    def rfc (self,rfc):
        self._rfc = rfc
    @fechaRegistro.setter
    def fechaRegistro (self,fechaRegistro):
        self._fechaRegistro = fechaRegistro
    @estatus.setter
    def estatus (self, estatus):
        self._estatus = estatus
