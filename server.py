import socket
import sqlite3
from datetime import datetime

# ---------- Configuración ----------
HOST = 'localhost'
PORT = 5000
DB_NAME = 'mensajes.db'

# ---------- Inicializar Base de Datos ----------
def inicializar_base_datos():
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS mensajes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                contenido TEXT NOT NULL,
                fecha_envio TEXT NOT NULL,
                ip_cliente TEXT NOT NULL
            )
        ''')
        conn.commit()
        conn.close()
        print("Base de datos inicializada correctamente.")
    except sqlite3.Error as e:
        print(f"Error al inicializar la base de datos: {e}")
        exit(1)  # Salir si no podemos usar la DB

# ---------- Inicializar el Socket TCP/IP ----------
def inicializar_socket():
    try:
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.bind((HOST, PORT))
        server_socket.listen(5)
        print(f"Servidor escuchando en {HOST}:{PORT}...")
        return server_socket
    except socket.error as e:
        print(f"Error al iniciar el servidor: {e}")
        exit(1)  # Salir si el puerto está ocupado o no podemos crear socket

# ---------- Guardar el Mensaje en la Base de Datos ----------
def guardar_mensaje(contenido, ip_cliente):
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        fecha_envio = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        cursor.execute('''
            INSERT INTO mensajes (contenido, fecha_envio, ip_cliente)
            VALUES (?, ?, ?)
        ''', (contenido, fecha_envio, ip_cliente))
        conn.commit()
        conn.close()
        return fecha_envio
    except sqlite3.Error as e:
        print(f"Error al guardar mensaje en la base de datos: {e}")

# ---------- Aceptar Conexiones y Recibir Mensajes ----------
def aceptar_conexiones(server_socket):
    while True:
        print("Esperando conexión de un cliente...")
        client_socket, client_address = server_socket.accept()
        print(f"Conexión establecida con {client_address}")

        with client_socket:
            while True:
                try:
                    data = client_socket.recv(1024)
                    if not data:
                        break  # Cliente cerró la conexión

                    mensaje = data.decode('utf-8')
                    print(f"Mensaje recibido de {client_address}: {mensaje}")

                    fecha_envio = guardar_mensaje(mensaje, client_address[0])

                    # Enviar respuesta de confirmación al cliente
                    respuesta = f"Mensaje recibido: {fecha_envio}"
                    client_socket.sendall(respuesta.encode('utf-8'))

                except socket.error as e:
                    print(f"Error durante la comunicación: {e}")
                    break

# ---------- Programa Principal ----------
def main():
    inicializar_base_datos()
    server_socket = inicializar_socket()
    aceptar_conexiones(server_socket)

if __name__ == "__main__":
    main()
