import mysql.connector

HOST_BD = "localhost" 
NOMBRE_BD = "paesabd"

PERFILES_BD = {
    "trabajadores": {
        "user": "trabajadores",
        "password": "PassTrabajador123!",
    },
    "ing.Admin": {
        "user": "ing.Admin",
        "password": "PassAdmin123!",
    },
}

rol_actual = "trabajadores"
conexion = None
cursor = None
def conectar(rol: str = None):
    global rol_actual, conexion, cursor
    if rol is not None:
        rol_actual = rol

    creds = PERFILES_BD.get(rol_actual, PERFILES_BD["trabajadores"])

    try:
        if conexion is not None and conexion.is_connected():
            if cursor is not None:
                cursor.close()
            conexion.close()

        conexion = mysql.connector.connect(
            host=HOST_BD,
            user=creds["user"],
            password=creds["password"],
            database=NOMBRE_BD,
        )
        cursor = conexion.cursor(buffered=True)
        return conexion
    except Exception as e:
        print(f"por el momento no es posible conectarse con la base de datos ({rol_actual}): {e}")
        conexion = None
        cursor = None
        return None
def obtener_rol_actual() -> str:
    return rol_actual

def obtener_cursor():
    global conexion, cursor
    if conexion is None or not conexion.is_connected():
        conectar(rol_actual)
    if conexion is not None and conexion.is_connected():
        cursor = conexion.cursor(buffered=True)
        return cursor
    return None
# Conexión inicial con el perfil restrictivo ('trabajadores')
conectar("trabajadores")


