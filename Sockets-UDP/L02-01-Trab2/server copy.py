import socket

# Recebe no porto SERVER PORT os comandos "IAM <nome>", "HELLO",
#    "HELLOTO <nome>" ou "KILLSERVER"
# "IAM <nome>" - regista um cliente como <nome>
# "HELLO" - responde HELLO <nome> se o cliente estiver registado
# "HELLOTO <nome>" - envia HELLO para o cliente <nome>
# "KILLSERVER" - mata o servidor

#constants definition
NULL = ''
#sockets communication parameters
SERVER_PORT = 12100
MSG_SIZE = 1024

#message info
TYPE = 0
USER_ID = 1

#return codes
OK          = 'OK: '
NOT_OK      = 'ERROR: '

#return sub-codes
REG_OK      = 'client successfully registered'
REG_UPDATED = 'client registration updated'
REG_NOT_OK  = 'client unsuccessfully registered'
INV_CLIENT  = 'client is not registered' # invalid client
INV_SESSION = 'client has no active session'  #no active session for the client"
INV_MSG     = 'invalid message type'
MISSING_PAR = 'missing parameter(s)'
EXIST_CLIENT= 'client already exists'

#generic functions

def find_client (addr, active_users):
    for key, val in list(active_users.items()):
        if val == addr:
            return key
    return NULL

#message handling functions
def register_client(msg_request, addr, active_users):
    if len(msg_request)>1:
        name = msg_request[USER_ID]
      
        #check for existing name
        if name in active_users:
            msg_reply = NOT_OK + EXIST_CLIENT + "\n"
            server_msg = msg_reply.encode()
        
        else:    
            # register the user
            msg_reply = OK + REG_OK + "\n"
            active_users[name] = addr
            server_msg = msg_reply.encode()
    else:
        msg_reply = NOT_OK + REG_NOT_OK + " " + MISSING_PAR + "\n"
        server_msg = msg_reply.encode()
    return(server_msg)


def reply_hello(addr, active_users):
    msg_reply = NOT_OK + INV_CLIENT + "\n"
    dst_name = find_client(addr, active_users)
    if (dst_name != NULL):
        msg_reply = 'HELLO' + ' ' + dst_name + "\n"
    server_msg = msg_reply.encode()
    return(server_msg)

def forward_hello(msg_request, addr, active_users):
    
    if len(msg_request)>1:
        dst_name = msg_request[USER_ID]
        src_name =  find_client(addr, active_users)
        msg_reply = NOT_OK + INV_SESSION + "\n"
        for key, val in list(active_users.items()):
            if key == dst_name:
                msg_reply = 'HELLO'   + ' ' + dst_name + ' from ' + src_name +"\n"
                addr = active_users[dst_name]
                break
    else:
        msg_reply = NOT_OK + MISSING_PAR + "\n"
    server_msg = msg_reply.encode()
    return(server_msg, addr)

def invalid_msg(msg_request):
  respond_msg = "INVALID MESSAGE\n"
  msg_reply = NOT_OK + msg_request[TYPE] + ' ' + INV_MSG + "\n"
  server_msg = msg_reply.encode()
  return server_msg

def reply_who(active_users):
    msg_reply = OK + "Registered Users:\n"
    for key, val in list(active_users.items()):
        msg_reply += key + "\n"
    server_msg = msg_reply.encode()    
    return (server_msg)

#main code

active_users = {} #dict: key: user_name; val:user_address info: example:'maria'= ('127.0.0.1',17234)

server_sock = socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
server_sock.bind(('', SERVER_PORT))

while True:
    (client_msg, client_addr) = server_sock.recvfrom(MSG_SIZE)
    msg_request = client_msg.decode().split()
    if len(msg_request)> 0:
        request_type = msg_request[TYPE]
        if(request_type == "IAM"):
            server_msg = register_client(msg_request, client_addr, active_users)
        elif(request_type == "HELLO"):
            server_msg = reply_hello(client_addr, active_users)
        elif(request_type == "HELLOTO"):
            (server_msg, client_addr) = forward_hello(msg_request, client_addr, active_users)
        elif(request_type == "WHO"):
            server_msg = reply_who(active_users)
        elif(request_type == "KILLSERVER"):
            break
        else:
            server_msg = invalid_msg(msg_request)
    else:
        msg_reply = NOT_OK + INV_MSG + "\n"
        server_msg = msg_reply.encode()
       
    server_sock.sendto(server_msg, client_addr)
server_sock.close()
