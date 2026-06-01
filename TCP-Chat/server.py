import threading
import socket
import dotenv

# recover configuration from .env file
host = dotenv.get_key('.env', 'HOST')
port = int(dotenv.get_key('.env', "PORT"))

clients = []    # ipv4/TCP Socket Objects
nicknames = [] 
messages = []


def broadcast(message : str, client : object) -> None:
    for user in clients:
        if user == client:
            continue
        user.send(message.encode("utf-8"))


def handle(client):
    while True:
        try:
            message = client.recv(1024)
            broadcast(str(message.decode("utf-8")), client)
        except:
            index = clients.index(client)
            clients.remove(client)
            nickname = nicknames[index]
            broadcast(f"{nickname} has left the chat room.", client)
            nicknames.remove(nickname)
            break

def receive():
    print("Server is listening...")
    while True:
        client, address = server.accept()
        print(f"{address} Connected to the server.")

        client.send("NICK".encode("utf-8"))
        nickname = client.recv(1024).decode("utf-8")
        print(f"Address {address} has registered nickname {nickname}.")

        clients.append(client)
        nicknames.append(nickname)
        broadcast(f"{nickname} has joined the chat room.", client)

        thread = threading.Thread(target=handle, args=(client,))
        thread.start()


# Set up the server socket such that it'll close automatically
with socket.socket() as server: # ipv4/TCP socket object
    server.bind((host, port))
    server.listen()
    receive()
