import socket
import json

cliente = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

secuencia = 1

print("Cliente UDP iniciando.")

while True:
    estado = input("Escribe el estado del equipo: ")

    datos = {
        "secuencia": secuencia,
        "estado": estado
    }

    mensaje = json.dumps(datos).encode("utf-8")
    cliente.sendto(mensaje, ("127.0.0.1", 5001))

    secuencia += 1

    if estado.lower() == "salir":
        break

cliente.close()
print("Cliente UDP cerrado.")