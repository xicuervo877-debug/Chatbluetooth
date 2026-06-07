import socket
import threading
from cifrado_caesar import encrypt, decrypt

def recibir(s):
    while True:
        try:
            msg = s.recv(1024).decode()
            if not msg:
                break
            print(f"\n[Recibido cifrado]: {msg}")
            print(f"[Descifrado]: {decrypt(msg)}")
        except:
            break

def enviar(s):
    while True:
        msg = input()
        s.send(encrypt(msg).encode())

if __name__ == "__main__":
    s = socket.socket()
    s.connect(("127.0.0.1", 5000))
    print("Conectado a 127.0.0.1:5000")
    threading.Thread(target=recibir, args=(s,), daemon=True).start()
    enviar(s)