import socket
import json

servidor = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
servidor.bind(("127.0.0.1", 5001))

print("Servidor UDP iniciando...")
print("Esperando notificaciones...")

ultima_secuencia = 0

while True:
    datos, direccion = servidor.recvfrom(1024)
    mensaje = json.loads(datos.decode("utf-8"))

    secuencia = mensaje["secuencia"]
    estado = mensaje["estado"]

    if secuencia != ultima_secuencia + 1:
        print("Advertencia: mensaje perdido o fuera de orden.")

    ultima_secuencia = secuencia

    print("Secuencia:", secuencia)
    print("Notificación recibida:", estado)

    if estado.lower() == "salir":
        break

servidor.close()
print("Servidor UDP cerrado.")