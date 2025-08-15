import pymysql

# Configuración de la base de datos
db_host = "TU_DIRECCION_RDS"
db_user = "TU_USUARIO_RDS"
db_password = "TU_CONTRASEÑA_RDS"
db_name = "TU_BASE_DE_DATOS" # O el nombre por defecto

try:
    # Conecta a la base de datos
    conn = pymysql.connect(
        host=db_host,
        user=db_user,
        password=db_password,
        database=db_name,
        connect_timeout=5
    )
    message = "¡Conexión a la Base de Datos Exitosa!"
except Exception as e:
    message = f"Conexión fallida: {e}"

# Simplemente imprime el mensaje en la consola
print(message)