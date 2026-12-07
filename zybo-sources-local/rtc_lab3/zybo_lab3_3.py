# -*- coding: utf-8 -*-
"""
Created on Sun Jan  3 18:55:18 2021

@author: Net

$list 250
$comment TCP/IP server with Command Processor

"""
import socket
import types
import selectors
import time,os,platform

# import multiprocessing for processes, queues and socket connections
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


#-------------------------------------------------------------
# COMMAND Processor for the console/GUI commands       
#-------------------------------------------------------------
class CmdProcessor:
    def __init__(self,cmd_dict):
        self.cmdDict = cmd_dict
    def execute(self,cmd_line):
        tokens = cmd_line.split()
        if len(tokens):
            if tokens[0] in cmd_dict:
                return cmd_dict[tokens[0]],tokens
            else:
                return None,None
        else:
            return None,None


#===================================================================
# GENERAL COMMANDS
#===================================================================
def onCmd_Help(args):
    print('Available Commands:')
    cmd_list = []
    for key in cmd_dict:
        cmd_list.append(key)
        print("  ",key)
    return True,['OK']+cmd_list
        
def onCmd_Example(args):
    print('got command:',args, 'len=',len(args))
    if len(args):
        print('Execute example command...')
    response = ['OK'] + args
    print('response=',response)
    return True, response

def onCmd_SetDateTime(args):
    print('got command:',args, 'len=',len(args))
    if len(args) ==3:
        date_time_str = '{} {}'.format(args[1],args[2])
        os.system('date --set="{}"'.format(date_time_str))
        time_now = time.time()
        time_string = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(time_now))   
        print('ZYBO system time set to :',time_string)  
    return True,['OK']

def onCmd_System(args):
    import subprocess
    cmd = ' '.join(args[1:]) # exclude the first argument 'system'
    print('system command = ',args[1:],cmd)
    result = subprocess.check_output(cmd, shell=True)
    result = result.decode('utf-8')    # convert to ascii string
    return True,[result]

def onCmd_Exit(args):
    global run_application
    print('got command: exit')
    run_application = False
    return True,['OK']



#=======================================================================
#
#       M A I N   C o d e
#
#=======================================================================

if __name__ == '__main__':
      
    # create command line interface dictionary
    cmd_dict                = {}
    cmd_dict['?']           = onCmd_Help
    cmd_dict['example']     = onCmd_Example
    cmd_dict['setdatetime'] = onCmd_SetDateTime
    cmd_dict['system']      = onCmd_System
    cmd_dict['exit']        = onCmd_Exit
    
    # Class for the command line processor which parses the command dictionary
    cmd = CmdProcessor(cmd_dict)
       
    port = 10001
    host = '192.168.1.103'

    sel = selectors.DefaultSelector()
     
    lsock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    lsock.bind((host, port))
    lsock.listen(1)
    print('listening on', (host, port))
    lsock.setblocking(False)
    sel.register(lsock, selectors.EVENT_READ, data=None)
    
    time.sleep(1)
      
    run_application = True
    while run_application:
        events = sel.select(timeout=None)
        for key, mask in events:
            if key.data is None:
                accept_wrapper(key.fileobj)
            else:
                ret,val,sock = service_connection(key, mask)
                if ret:
                    print('received CMD:',val)
                    msg = val.decode()
                    msg_token = msg.split()
                    print('received from Client:',msg,' tokens: ',msg_token)
                    f,args = cmd.execute(msg)
                    print(f,args)
                    if f is not None:
                        try:
                            print(msg,args)
                            resp,val = f(args)
                            if resp is not None:
                                if resp:
                                    resp_str = ''
                                    print('response',val,type(val), len(val))
                                    for i in range(len(val)):
                                        resp_str += (' '+val[i])
                                    sock.send(str.encode(resp_str))
                            print(msg)
                        except:
                            print('ERROR in function call')
                    else:
                        print(msg,': command NOT supported!')
                        sock.send(str.encode('NACK '+msg))

    print('exit from server')            
                
            




    
           
