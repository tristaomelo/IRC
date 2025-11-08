
import socket
import threading

server_ip = '127.0.0.1'
server_port = 9994
MSG_SIZE = 4096

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((server_ip, server_port))
server.listen(5)  # max backlog of connections

print ('Listening on {}:{}'.format(server_ip, server_port))


def handle_client_connection(client_socket):
    print ('Server connect to client {}:{}'.format(address[0], address[1]))

    while (1):
        msg_from_client = client_socket.recv(MSG_SIZE)
        if not msg_from_client:  # empty strings are False
            break

        print ('msg_from_client', msg_from_client)

        msg_client = msg_from_client.split()
        
        if msg_client[0] == "PUT":
            
            id = msg_client[1]
            stored_msgs[id] = msg_client[2]
            msg_to_client = "200 ok"
        elif msg_client[0] == "GET":
            id = msg_client[1]
            for key in list(stored_msgs.keys()):
                if  key == id:
                    msg_to_client = stored_msgs[key]
        else:
            msg_to_client = msg_from_client.upper()
        
        print ('msg_to_client', msg_to_client)

        client_socket.send(msg_to_client)
    client_socket.close()

stored_msgs = {}

while True:
    client_sock, address = server.accept()
    print ('Accepted connection from {}:{}'.format(address[0], address[1]))
    client_handler = threading.Thread(
        target=handle_client_connection,
        args=(client_sock,)  # without comma you'd get a... TypeError: handle_client_connection() argument after * must be a sequence, not _socketobject
    )
    client_handler.start()
