import socket

server_port = 9994
server_ip = '127.0.0.1'
MSG_SIZE = 4096

hostname, sld, tld, port = 'www', 'tecnico', 'ulisboa.pt', 80
target = '{}.{}.{}'.format(hostname, sld, tld)

# create an ipv4 (AF_INET) socket object using the tcp protocol (SOCK_STREAM)
client_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# connect the client
client_sock.connect((server_ip, server_port))

response= 'MSG'
while (response!= 'SAIR'):
    # message to send to the server
    user_data  = input ('msg to send: ')
    msg_to_server = user_data
    client_sock.send(msg_to_server.encode('utf-8'))

    # message received from the server
    msg_from_server = client_sock.recv(MSG_SIZE)
    response = msg_from_server.decode()
    print ('Received {}'.format(response))
client_sock.close()
