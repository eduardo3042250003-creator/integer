from datetime import date
import conexionbd
from estilos import obtener_colores, estilizar_entry, crear_boton_redondeado, estilizar_tabla, estilizar_boton_accion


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


class Materiales:
    def __init__(self, nombre, descripcion, medida, precioU, cantidad, comprado, cotizacion):
        self._nombre = nombre
        self._descripcion = descripcion
        self._medida = medida
        self._precioU = precioU
        self._cantidad = cantidad
        self._comprado = comprado
        self._cotizacion = cotizacion

    def insertar(self):
        cur = None
        conn = None
        try:
            conn, cur = _obtener_bd()
            sql = "INSERT INTO materiales VALUES (null, %s, %s, %s, %s, %s, %s, %s)"
            valores = (
                self._nombre,
                self._descripcion,
                self._medida,
                self._precioU,
                self._cantidad,
                self._comprado,
                self._cotizacion,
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
    def consultar():
        cur = None
        try:
            _, cur = _obtener_bd()
            sql = "select * from materiales"
            cur.execute(sql)
            return cur.fetchall()
        except Exception as e:
            print(f"Error detallado en SQL: {e}")
            return []
        finally:
            if cur is not None:
                cur.close()

    @staticmethod
    def consultarId(id: int):
        cur = None
        try:
            _, cur = _obtener_bd()
            sql = "select id, nombre, descrpcion, medida, precioU, cantidad, comprado from materiales where cotizacion = %s"
            cur.execute(sql, (id,))
            return cur.fetchall()
        except Exception as e:
            print(f"Error detallado en SQL: {e}")
            return []
        finally:
            if cur is not None:
                cur.close()
    @staticmethod
    def consultarCotId():
        cur = None
        try:
            _, cur = _obtener_bd()
            sql = "select numCotizacion from cotizaciones where estado = 'aceptado'"
            cur.execute(sql)
            return cur.fetchall()
        except Exception as e:
            print(f"Error detallado en SQL: {e}")
            return []
        finally:
            if cur is not None:
                cur.close()

    @staticmethod
    def consultarPorID(id):
        cur = None
        try:
            _, cur = _obtener_bd()
            sql = "select * from materiales where id = %s"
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
    def matID(id):
        cur = None
        try:
            _, cur = _obtener_bd()
            sql = "select id, nombre, descrpcion, medida, precioU, cantidad, comprado from materiales where cotizacion = %s"
            valores = (id,)
            cur.execute(sql, valores)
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
            sql = "delete from materiales where id = %s"
            valores = (id,)
            cur.execute(sql, valores)
            conn.commit()
            return True
        except Exception as e:
            if conn is not None:
                conn.rollback()
            print(f"Error al eliminar material: {e}")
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
                UPDATE materiales
                SET nombre = %s, descrpcion = %s, medida = %s, precioU = %s, cantidad = %s
                WHERE id = %s
            """
            valores = (self._nombre, self._descripcion, self._medida, self._precioU, self._cantidad, id)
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

    @staticmethod
    def obtenerDatos():
        cur = None
        try:
            _, cur = _obtener_bd()
            sql = "SELECT id, nombre, apellido1 FROM trabajadores"
            cur.execute(sql)
            return cur.fetchall()
        except Exception as e:
            print(f"Error al obtener datos: {e}")
            return []
        finally:
            if cur is not None:
                cur.close()

    @staticmethod
    def marcarAceptada(num_cot: int):
        cur = None
        conn = None
        try:
            conn, cur = _obtener_bd()
            sql = """
                UPDATE materiales
                SET comprado = IF(comprado = 1, 0, 1)
                WHERE id = %s
            """
            cur.execute(sql, (num_cot,))
            conn.commit()
            return True
        except Exception as e:
            if conn is not None:
                conn.rollback()
            print("Error en alternarComprado:", e)
            return False
        finally:
            if cur is not None:
                cur.close()

    @staticmethod
    def cambiarAprobado(num_cot):
        cur = None
        conn = None
        try:
            conn, cur = _obtener_bd()
            sql_cot = """
                UPDATE cotizaciones
                SET estado = 'en proceso'
                WHERE numCotizacion = %s
            """
            cur.execute(sql_cot, (num_cot,))

            sql_proyecto = """
                INSERT INTO proyectos (
                    fechaInicio,
                    fechaFinal,
                    cometarios,
                    estatus,
                    ordenProyecto,
                    estatusCob,
                    fechaEntreg,
                    fechaPago,
                    totalPagar
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            valores_proyecto = (
                date.today(),
                "0000-00-00",
                None,
                "Por Empezar",
                num_cot,
                "sin pago",
                "0000-00-00",
                "0000-00-00",
                0,
            )
            cur.execute(sql_proyecto, valores_proyecto)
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

    #set y get`
    #get
    @property
    def nombre(self):
        return self.nombre
    @property
    def descripcion(self):
        return self.descripcion
    @property
    def medida(self):
        return self._medida
    @property
    def precioU(self):
        return self.precioU
    @property
    def comprado(self):
        return self._comprado
    @property
    def cotizacion(self):
        return self._cotizacion
    ##set
    @nombre.setter
    def nombre (self,nombre):
        self.nombre = nombre
    @descripcion.setter
    def descripcion (self,descripcion):
        self.descripcion = descripcion
    @medida.setter
    def medida (self, medida):
        self._medida = medida
    @precioU.setter 
    def precioU (self,precioU):
        self._precioU = precioU
    @comprado.setter
    def comprado(self, comprado):
        self._comprado = comprado
    @cotizacion.setter
    def cotizacion (self, cotizacion):
        self._cotizacion = cotizacion
