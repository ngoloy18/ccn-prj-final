from pynput import keyboard
import socket

def client_program():
    host = "127.0.0.1"
    port = 12345

    client_socket = socket.socket()
    client_socket.connect((host, port))

    print("Connected to server!")
    print("Use WASD to move and Q to quit.")

    def on_press(key):
        if hasattr(key, "char"):
            if key.char in ("w", "a", "s", "d", "q"):
                client_socket.sendall(key.char.encode())

                if key.char == "q":
                    return False

    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()

    client_socket.close()

if __name__ == "__main__":
    client_program()