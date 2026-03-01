import socket
import threading

#Funcion que maneja los distintos tipos de operaciones que puede recibir del usuario
def operaciones(num1,op,num2):

    #Ejecución según el operador recibido
    if op == "+":
            resultado = num1 + num2
    elif op == "-":
            resultado = num1 - num2
    elif op == "*":
            resultado = num1 * num2
    elif op == "/":
        #Validacion para evitar división entre 0
        if num2 != 0:
            resultado = num1 / num2
        else:
            return "ERROR: No se puede dividir entre cero"
    else:
         return "ERROR: Operador no valido"
    
    print(f"Resultado obtenido: {resultado}")

    return f"Resultado = {resultado}"

#Funcion que permite manejar la comunicacion entre los diferentes clientes.
def manejar_cliente(cliente, direccion):
    print(f"conectado a: {direccion}")

    #Bucle que mantiene activa la comunicación
    while True:
        mensaje = cliente.recv(1024)

        if mensaje.decode() == "2":
            print(f"Cliente {direccion} desconectado")
            break

        print(f"[{direccion}] dice: {mensaje.decode()}")

        #Se separa el mensaje en una lista usando espacios
        lista = mensaje.decode().split()

        #Validacion de que el formato sea correcto (3 elementos)
        if len(lista) == 3:
            #Validación adicional para asegurar que se hayan ingresado dos números
            try:
                num1 = float(lista[0])
                num2 = float(lista[2])
                op = lista[1]
                cliente.send(f"{operaciones(num1,op,num2)}".encode())
            except ValueError:
                cliente.send("ERROR: Uno de los numeros ingresados no es un numero".encode())        
        else:
            cliente.send("ERROR: El formato de la operación es incorrecto".encode())

    cliente.close()

#Se crea el servidor
servidor = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

#Enlazar la ip y el puerto
servidor.bind(("127.0.0.1", 5000))

#A la espera de conexiones
servidor.listen(6)

print("Servidor esperando conexiones...")

#Ciclo para poder iniciar el hilo de cada conexión respectivamente
while True:
    cliente, direccion = servidor.accept()

    hilo = threading.Thread(target=manejar_cliente, args=(cliente,direccion))

    hilo.daemon = True

    hilo.start()
