import socket
import threading
from cifrado_caesar import encrypt, decrypt

def recibir(conn):
    while True:
        try:
            msg = conn.recv(1024).decode()
            if not msg:
                break
            print(f"\n[Recibido cifrado]: {msg}")
            print(f"[Descifrado]: {decrypt(msg)}")
        except:
            break

def enviar(conn):
    while True:
        msg = input()
        conn.send(encrypt(msg).encode())

if __name__ == "__main__":
    s = socket.socket()
    s.bind(('', 5000))
    s.listen(1)
    print("Esperando conexión...")
    conn, addr = s.accept()
    print(f"Conectado desde {addr}")
    threading.Thread(target=recibir, args=(conn,), daemon=True).start()
    enviar(conn)