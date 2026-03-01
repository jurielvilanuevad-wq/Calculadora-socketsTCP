import socket

#Se crea el cliente 
cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#Realizamos la conexión
cliente.connect(("127.0.0.1",5000))

print("Bienvenido a esta calculadora")

while True:
    #Enviar operación al servidor
    print("\nFORMATO: [num1 - operación - num2] \n Ejemplo: 5 + 2")
    mensaje = input(str("¿Qué operación deseas realizar?\n> "))
    cliente.send(mensaje.encode())

    #Se recibe respuesta del lado del servidor
    respuesta = cliente.recv(1024)
    print("Servidor responde -> ", respuesta.decode())

    #Se le da la opción al cliente de salir y terminar la conexión
    checkpoint = input(str("Ingrese cualquier carácter para seguir usando (2 para salir)... "))
    if checkpoint == "2":
        print("Cerrando conexión...")
        mensaje = "2"
        cliente.send(mensaje.encode())
        break

cliente.close()
