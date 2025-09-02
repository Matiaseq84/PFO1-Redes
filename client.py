import socket

# ---------- Configuración ----------
HOST = 'localhost'
PORT = 5000

# ---------- Programa Principal ----------
def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        try:
            client_socket.connect((HOST, PORT))
            print(f"Conectado al servidor {HOST}:{PORT}")

            while True:
                mensaje = input("Escribe un mensaje ('éxito' para salir): ")
                if mensaje.lower() == 'éxito':
                    print("Cerrando conexión...")
                    break

                client_socket.sendall(mensaje.encode('utf-8'))

                respuesta = client_socket.recv(1024).decode('utf-8')
                print(f"Respuesta del servidor: {respuesta}")

        except socket.error as e:
            print(f"Error de conexión: {e}")

if __name__ == "__main__":
    main()
