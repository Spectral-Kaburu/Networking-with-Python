import socket
import threading
import dotenv

client = socket.socket()
host = dotenv.get_key('.env', 'HOST')
port = int(dotenv.get_key('.env', "PORT"))

nickname = input(str("Type in your preferred username: "))

# try connecting to the host successfully, otherwise report to terminal
client.connect((host, port))
try:
    print(f"Connection to {host} successful!")
except:
    print("An error occurred while connecting...")
    exit(1)

def receive():
    while True:
        try:
            message = client.recv(1024).decode("utf-8")
            if message == "NICK":
                client.send(nickname.encode("utf-8"))
            else: print(message)
        except:
            print("An error occurred!!")
            client.close()
            break


def write():
    while True:
        message = f'{nickname} : {input(str(""))}'
        client.send(message.encode("utf-8"))


receive_thread = threading.Thread(target=receive)
write_thread = threading.Thread(target=write)
receive_thread.start()
write_thread.start()


