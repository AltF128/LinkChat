import socket
import threading
from colorama import Fore, Style, init

init(autoreset=True)  # Initialize colorama

nickname = input("Choose a name: ")

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("127.0.0.1", 44444))

# Define colors for some nicknames or assign dynamically
nickname_colors = {}

# List of colors to cycle through
colors = [Fore.RED, Fore.GREEN, Fore.YELLOW, Fore.BLUE, Fore.MAGENTA, Fore.CYAN]

def get_color_for_nickname(name):
    if name not in nickname_colors:
        # Assign a color from the list, cycling through
        color = colors[len(nickname_colors) % len(colors)]
        nickname_colors[name] = color
    return nickname_colors[name]

def receive():
    while True:
        try:
            message = client.recv(1024).decode("ascii")
            if message == "NICK":
                client.send(nickname.encode("ascii"))
            else:
                # Extract nickname from message format "nickname: message"
                if ": " in message:
                    sender, msg = message.split(": ", 1)
                    color = get_color_for_nickname(sender)
                    print(f"{color}{sender}{Style.RESET_ALL}: {msg}")
                else:
                    # For system messages like "nickname joined the chat"
                    print(message)
        except:
            print("An error occurred")
            client.close()
            break

def write():
    while True:
        message = f"{nickname}: {input('')}"
        client.send(message.encode("ascii"))

receive_thread = threading.Thread(target=receive)
receive_thread.start()

write_thread = threading.Thread(target=write)
write_thread.start()
