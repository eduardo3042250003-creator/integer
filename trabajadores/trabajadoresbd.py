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


class Trabajadores:
    def __init__(
        self,
        nombre,
        apellido1,
        apellido2,
        username,
        password,
        puesto,
        telefono,
        email,
        estatus,
        fechaRegistro,
    ):
        self._nombre = nombre
        self._apellido1 = apellido1
        self._apellido2 = apellido2
        self._username = username
        self._password = password
        self._puesto = puesto
        self._telefono = telefono
        self._email = email
        self._estatus = estatus
        self._fechaRegistro = fechaRegistro

    def insertar(self):
        cur = None
        conn = None
        try:
            conn, cur = _obtener_bd()
            sql = "INSERT INTO trabajadores VALUES (null, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
            valores = (
                self._nombre,
                self._apellido1,
                self._apellido2,
                self._username,
                self._password,
                self._puesto,
                self._telefono,
                self._email,
                self._estatus,
                self._fechaRegistro,
            )
            cur.execute(sql, valores)
            conn.commit()
            return True
        except Exception as e:
            if conn is not None:
                conn.rollback()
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
            sql = "select * from trabajadores where id = %s"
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
    def consultar():
        cur = None
        try:
            _, cur = _obtener_bd()
            sql = "select * from trabajadores"
            cur.execute(sql)
            return cur.fetchall()
        except Exception as e:
            print(f"Error detallado en SQL: {e}")
            return []
        finally:
            if cur is not None:
                cur.close()

    @staticmethod
    def validarLogin(username: str, password: str):
        cur = None
        try:
            _, cur = _obtener_bd()
            sql = """
                SELECT username, password, puesto, estatus
                FROM trabajadores
                WHERE username = %s AND estatus = 'activo'
            """
            cur.execute(sql, (username,))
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
        conn = None
        try:
            conn, cur = _obtener_bd()
            sql = "delete from trabajadores where id = %s"
            valores = (id,)
            cur.execute(sql, valores)
            conn.commit()
            return True
        except Exception as e:
            if conn is not None:
                conn.rollback()
            print(f"Error al eliminar trabajador: {e}")
            return False
        finally:
            if cur is not None:
                cur.close()

    def actualizar(self, id):
        cur = None
        conn = None
        try:
            conn, cur = _obtener_bd()
            sql = """
                UPDATE trabajadores
                SET nombre = %s, apellido1 = %s, apellido2 = %s, username = %s,
                    password = %s, puesto = %s, telefono = %s, email = %s,
                    estatus = %s, fechaRegistro = %s
                WHERE id = %s
            """
            valores = (
                self._nombre,
                self._apellido1,
                self._apellido2,
                self._username,
                self._password,
                self._puesto,
                self._telefono,
                self._email,
                self._estatus,
                self._fechaRegistro,
                id,
            )
            cur.execute(sql, valores)
            conn.commit()
            return True
        except Exception as e:
            if conn is not None:
                conn.rollback()
            print(f"Error al actualizar: {e}")
            return False
        finally:
            if cur is not None:
                cur.close()
    @property
    def nombre(self):
        return self._nombre
    @nombre.setter
    def nombre (self, nombre):
        self._nombre = nombre
    @property
    def apellido1(self):
        return self._apellido1
    @apellido1.setter
    def apellido1 (self, apellido1):
        self._apellido1 = apellido1
    @property
    def apellido2(self):
        return self._apellido2
    @apellido2.setter
    def apellido2 (self, apellido2):
        self._apellido2 = apellido2
    @property
    def username(self):
        return self._username
    @username.setter
    def username (self, username):
        self._username = username
    @property
    def puesto(self):
        return self._puesto
    @puesto.setter
    def puesto (self, puesto):
        self._puesto = puesto
    @property
    def telefono(self):
        return self._telefono
    @telefono.setter
    def telefono (self, telefono):
        self._telefono = telefono
    @property
    def email(self):
        return self._email
    @email.setter
    def email (self, email):
        self._email = email
    @property
    def estatus(self):
        return self._estatus
    @estatus.setter
    def estatus (self, estatus):
        self._estatus = estatus
    @property
    def fechaRegistro(self):
        return self._fechaRegistro
    @fechaRegistro.setter
    def fechaRegistro (self, fechaRegistro):
        self._fechaRegistro = fechaRegistro


    #set 
    @nombre.setter
    def nombre (self,nombre):
        self._nombre = nombre
        