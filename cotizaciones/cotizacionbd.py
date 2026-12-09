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


class Cotizaciones:
    def __init__(
        self,
        total,
        estado,
        revisado,
        ordenCompra,
       
        tiempo,
        trabajadores,
        id_cliente,
        descripcion,
    ):
        self._total = total
        self._estado = estado
        self._revisado = revisado
        self._ordenCompra = ordenCompra

        self._tiempo = tiempo
        self._trabajadores = trabajadores
        self._id_cliente = id_cliente
        self._descripcion = descripcion

    def insertar(self):
        cur = None
        try:
            conn, cur = _obtener_bd()
            sql = "INSERT INTO cotizaciones VALUES (null, %s, %s, %s, %s, %s, %s, %s, %s)"
            valores = (
                self._total,
                self._estado,
                self._revisado,
                self._ordenCompra,
                self._tiempo,
                self._trabajadores,
                self._id_cliente,
                self._descripcion,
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
            sql = "select * from cotizaciones"
            cur.execute(sql)
            return cur.fetchall()
        except Exception as e:
            print(f"Error detallado en SQL: {e}")
            return []
        finally:
            if cur is not None:
                cur.close()

    @staticmethod
    def consultarCotId(id: int):
        cur = None
        try:
            _, cur = _obtener_bd()
            sql = """
            SELECT
                cot.numCotizacion,
                cot.total,
                cot.estado,
                CONCAT_WS(' ', t.id, t.nombre, t.apellido1) AS revisado_por,
                cot.ordenCompra,
                cot.tiempo,
                cot.trabajadores,
                CONCAT_WS(' ', cli.id, cli.nombre) AS cliente,
                cot.descripcion
            FROM cotizaciones AS cot
            LEFT JOIN trabajadores AS t ON cot.revisado = t.id
            LEFT JOIN clientes AS cli ON cot.id_cliente = cli.id
            WHERE cot.numCotizacion = %s
            """
            cur.execute(sql, (id,))
            return cur.fetchone()
        except Exception as e:
            print("Error en consultarCotId:", e)
            return None
        finally:
            if cur is not None:
                cur.close()

    @staticmethod
    def consultarNombres():
        cur = None
        try:
            _, cur = _obtener_bd()
            sql = "select id, nombre from clientes"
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
            sql = "delete from cotizaciones where id = %s"
            valores = (id,)
            cur.execute(sql, valores)
            conn.commit()
            return True
        except Exception as e:
            print(f"Error al eliminar cotización: {e}")
            return False
        finally:
            if cur is not None:
                cur.close()

    @staticmethod
    def obtenerDatosTrab():
        cur = None
        try:
            _, cur = _obtener_bd()
            sql = "select id, nombre, apellido1 from trabajadores"
            cur.execute(sql)
            return cur.fetchall()
        except Exception as e:
            print(f"Error detallado en SQL: {e}")
            return []
        finally:
            if cur is not None:
                cur.close()

    @staticmethod
    def consultarCot():
        cur = None
        try:
            _, cur = _obtener_bd()
            sql = """
                SELECT c.numCotizacion, cl.nombre AS cliente, c.total, c.descripcion, c.estado
                FROM cotizaciones AS c
                LEFT JOIN clientes AS cl ON c.id_cliente = cl.id
                WHERE c.estado IN ('nuevo', 'en revision', 'aceptado')
            """
            cur.execute(sql)
            return cur.fetchall()
        except Exception as e:
            print(f"Error en consultarCot: {e}")
            return []
        finally:
            if cur is not None:
                cur.close()

    def actualizar(self, id):
        cur = None
        try:
            conn, cur = _obtener_bd()
            sql = """
                UPDATE cotizaciones
                SET total = %s, estado = %s, revisado = %s, ordenCompra = %s, tiempo = %s, trabajadores = %s,
                    id_cliente = %s, descripcion = %s
                WHERE numCotizacion = %s
            """
            valores = (
                self._total,
                self._estado,
                self._revisado,
                self._ordenCompra,

                self._tiempo,
                self._trabajadores,
                self._id_cliente,
                self._descripcion,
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
       
    @property
    def total(self):
        return self>self._total
    @property
    def estado (self):
        return self._estado
    @property
    def revisado(self):
        return self._revisado
    @property
    def ordenCompra(self):
        return self._ordenCompra

    @property
    def tiempo(self):
        return self._tiempo
    @property
    def trabajadores(self):
        return self._trabajadores
    #SET
    @total.setter
    def total (self,total):
        self._total = total
    @estado.setter
    def estado (self,estado):
        self._estado = estado
    @revisado.setter
    def revisado (self,revisado):
        self._revisado = revisado
    @ordenCompra.setter
    def ordenCompra (self,ordenCompra):
        self._ordenCompra = ordenCompra

    @tiempo.setter
    def tiempo (self,tiempo):
        self._tiempo = tiempo
    @trabajadores.setter
    def tiempo (self,trabajadores):
        self._trabajadores = trabajadores








        