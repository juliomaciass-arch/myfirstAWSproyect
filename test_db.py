import pymysql

# Configuración de la base de datos
db_host = ".....rds.amazonaws.com"
db_user = "admin"
db_password = "password"
db_name = "mi_pr" # O el nombre por defecto

try:
    conn = pymysql.connect(host=db_host, user=db_user, password=db_password, database=db_name)
    cursor = conn.cursor()

    # Ejecuta una consulta para obtener los nombres de los usuarios
    cursor.execute("SELECT nombre FROM usuarios")
    results = cursor.fetchall()

    print("Usuarios encontrados:")
    for row in results:
        print(f"- {row[0]}")

except Exception as e:
    print(f"Error: {e}")
finally:
    if 'conn' in locals() and conn.open:
        conn.close()
