import socket
import json

# Crear servidor
servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Dirección y puerto
servidor.bind(("127.0.0.1", 5000))

# Esperar conexiones
servidor.listen(1)
print("Servidor iniciando...")
print("Esperando conexión de un cliente...")

# Aceptar conexión
conexion, direccion = servidor.accept()
print("Cliente conectado:", direccion)

# Recibir mensajes JSON
buffer = ""

while True:
    datos = conexion.recv(1024).decode("utf-8")

    if not datos:
        break

    buffer += datos

    while "\n" in buffer:
        linea, buffer = buffer.split("\n", 1)

        mensaje = json.loads(linea)
        texto = mensaje["mensaje"]

        print("Mensaje recibido:", texto)

        if texto.lower() == "salir":
            break

    if texto.lower() == "salir":
        break

conexion.close()
servidor.close()
print("Servidor cerrado.")