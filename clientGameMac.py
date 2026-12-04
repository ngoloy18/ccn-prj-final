
from pynput import keyboard
import socket
import sys


def client_program():
    host = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
    port = 12345

    client_socket = socket.socket()
    client_socket.connect((host, port))
    client_socket.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)

    pressed_keys = set()

    print("Connected to server!")
    print("WASD: Move")
    print("R: Restart")
    print("Q: Quit")

    def on_press(key):
        char = getattr(key, "char", None)

        if not char:
            return

        char = char.lower()

        try:
            if char in ("w", "a", "s", "d"):
                if char not in pressed_keys:
                    pressed_keys.add(char)
                    client_socket.sendall(char.encode())

            elif char == "r":
                client_socket.sendall(b"r")

            elif char == "q":
                client_socket.sendall(b"q")
                return False

        except OSError:
            print("Server disconnected.")
            return False

    def on_release(key):
        char = getattr(key, "char", None)

        if not char:
            return

        char = char.lower()

        if char in pressed_keys:
            pressed_keys.discard(char)

            try:
                client_socket.sendall(char.upper().encode())
            except OSError:
                return False

    try:
        with keyboard.Listener(
            on_press=on_press,
            on_release=on_release
        ) as listener:
            listener.join()
    finally:
        client_socket.close()


if __name__ == "__main__":
    client_program()
