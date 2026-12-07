# -*- coding: utf-8 -*-
"""
Created on Sun Jan  3 18:55:18 2021

@author: Net

$list 200
$comment TCP/IP Echo Server

"""
import socket
import types
import selectors
import time,os,platform

from multiprocessing import Process, Queue, Value, Array
from multiprocessing.connection import Listener, Client
       
#-------------------------------------------------------------
#  Multiconnection TCP/IP server functions
#-------------------------------------------------------------
def accept_wrapper(sock):
    conn, addr = sock.accept()  # Should be ready to read
    print('accepted connection from', addr)
    conn.setblocking(False)
    data = types.SimpleNamespace(addr=addr, inb=b'', outb=b'')
    events = selectors.EVENT_READ | selectors.EVENT_WRITE
    sel.register(conn, events, data=data)

def service_connection(key, mask):
    sock = key.fileobj
    data = key.data
    if mask & selectors.EVENT_READ:
        try:
            recv_data = sock.recv(1024)  # Should be ready to read
            if recv_data:
                # data.outb += recv_data
                print('rcv',recv_data)
                return True,recv_data,sock
            else:
                print('closing connection to', data.addr)
                sel.unregister(sock)
                sock.close()
        except:
            print('CONNECTION ERROR')
            return False ,str.encode('ERROR'),sock
                    
    if mask & selectors.EVENT_WRITE:
        if data.outb:
            print('echoing', repr(data.outb), 'to', data.addr)
            sent = sock.send(data.outb)  # Should be ready to write
            data.outb = data.outb[sent:]
    return False,0,sock

#=======================================================================
#       M A I N   C o d e
#=======================================================================

if __name__ == '__main__':

    # socket address to which the server listens
    port = 10001
    host = '192.168.1.103'

    sel = selectors.DefaultSelector()
     
    lsock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    lsock.bind((host, port))
    lsock.listen(1)
    print('listening on', (host, port))
    lsock.setblocking(False)
    sel.register(lsock, selectors.EVENT_READ, data=None)
         
    run_application = True
    while run_application:
        events = sel.select(timeout=None)
        for key, mask in events:
            if key.data is None:
                accept_wrapper(key.fileobj)
            else:
                ret,val,sock = service_connection(key, mask)
                if ret:
                    msg = val.decode()     # decode bytes to string
                    print('received CMD:',val)
                    sock.send(str.encode('ECHO '+ msg)) # encode string into bytes

    print('exit from server')            
                
            




    
           
