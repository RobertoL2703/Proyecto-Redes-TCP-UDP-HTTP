import socket
import json

# Crear cliente
cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Conectarse al servidor
cliente.connect(("127.0.0.1", 5000))
print("Conectando al servidor.")
print("Escribe 'salir' para terminar.")

while True:
    mensaje = input("Escribe: ")
    datos = {"mensaje": mensaje}
    cliente.sendall((json.dumps(datos) + "\n").encode("utf-8"))

    if mensaje.lower() == "salir":
        break

cliente.close()
print("Cliente desconectado.")