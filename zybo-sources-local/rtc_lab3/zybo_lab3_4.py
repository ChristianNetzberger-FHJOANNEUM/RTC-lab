# -*- coding: utf-8 -*-
"""
Created on Sun Jan  3 18:55:18 2021

@author: Net
$list 350
$comment TCP/IP server with Memory Mapping to access registers

"""

import socket
import types
import selectors
import time,os,platform
import shutil
import mmap
import numpy as np
from threading import Thread

# import multiprocessing for processes, queues and socket connections
from multiprocessing import Process, Queue, Value, Array
from multiprocessing.connection import Listener, Client
 
      
#==========================================================================================
#  class Mem():
#
#  Read the file 'ip_cores.txt' which contains a dictionary 'ip_settings' of IP-Cores
#  This dictioary is exported from the PlatformGUI application and contains all
#  IP-cores in the FPGA. Each core has a unique name 'core-name' and a base_address.
#
#  Example: {'43C00000': ['dma', 'axi', '32', 'D:\\HDL\\ip_repo\\axi_dma_bridge'], 
#            '83C10000': ['regs', 'reg', '16', 'D:\\HDL\\ip_repo\\sbus_rtc_lib'] }
#
#  the first  ip-core name is 'dma', its physical address is 0x43C00000
#  the second ip-core name is 'regs',its physical address is 0x83C10000
#
#  Create memory mappings for these ip-cores and store them in the dictionary "self.ip_mmap"
#    --> Write to registers:   self.ip_mmap['core-name'].set_u32(reg_addr, reg_data)
#    --> Read from registers:  reg_data = self.ip_mmap['core-name'].get_u32(reg_addra)
#
#  Create a dictionary "self.core" to obtain the physical address with the key 'core-name'
#    --> physical_address = self.core['core-name']
#
from regBlockEMU import RegBlock  # physical access to memory 
class Mem():
    def __init__(self):

        path_ip = os.getcwd()+ '/ip_cores.txt'    # file containing the IP-settings
        self.ip_list = []
        try:
            self.ip_settings = eval(open(path_ip, 'r').read())  
            print('Available IP:',self.ip_settings)
            for i,key in enumerate(self.ip_settings):
                self.ip_list.append(key)
        except:
            pass

        self.ip_mmap = dict()
        for item in self.ip_list:
            print('ip core at {:X}'.format(int(item,16)))
            self.ip_mmap[item]=(RegBlock(int(item,16),0x1000))
        print('ip mmap dictionary',self.ip_mmap)    

        # create dictionary with mapping 'core-name':address
        self.core = {}
        for key in self.ip_settings:
            name =self.ip_settings[key][0]
            self.core[name] = key
        print('core dictionary=',self.core)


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
    print('got command: exit')
    shared_mem[3] = 1 #send exit command to background process
    return True,['OK']

def onCmd_SetReg(args): 
    if len(args) >= 3:
        ip   = args[1]          
        addr = int(args[2],16)           
        val  = int(args[3],16)           
        mem.ip_mmap[ip].set_u32(addr,val)
        #print("set ip {} reg {:02X} = {:08X}".format(ip,addr,val))
        return True,['OK']
    else:
        return True,['ERROR']

def onCmd_GetReg(args): 
    if len(args) >= 3:
        ip   = args[1]          
        addr = int(args[2],16)           
        #print('Command getreg ip={} addr={}'.format(ip,addr))
        val = [str(mem.ip_mmap[ip].get_u32(addr))]
        #print('command getreg data',val)
        return True, val
    else:
        return True,['ERROR']

def onCmd_GetRegN(args): 
    print('Command getregn')
    if len(args) >= 3:
        ip   = args[1]          
        addr = int(args[2],16)           
        regrange = int(args[3],16) 
        val      = []
        for i in range(regrange):         
            val.append (str(mem.ip_mmap[ip].get_u32(addr+i)))    
        return True, val
    else:
        return True,['ERROR']


        
#=======================================================================
#
#       M A I N   C o d e
#
#=======================================================================

if __name__ == '__main__':
    
    # get the current working directory - should be the location of the Python script on the SD-card    
    dir_path = os.path.dirname(os.path.realpath(__file__))
    print('\n================ TCP/IP Server ====================================')
    print("OS Version:               ",platform.system(),platform.release())
    print('OS name:                  ', os.name)
    print('Current Working Directory:',dir_path)
    print('process id:               ', os.getpid())


    # create command line interface dictionary
    cmd_dict                = {}
    cmd_dict['?']           = onCmd_Help
    cmd_dict['example']     = onCmd_Example
    cmd_dict['setdatetime'] = onCmd_SetDateTime
    cmd_dict['system']      = onCmd_System
    cmd_dict['exit']        = onCmd_Exit
    cmd_dict['getreg']      = onCmd_GetReg
    cmd_dict['setreg']      = onCmd_SetReg
    cmd_dict['getregn']     = onCmd_GetRegN
    
   
    # Command line processor which parses the command dictionary
    cmd = CmdProcessor(cmd_dict)

    # Memory mappings for the FPGA registers ----------
    mem = Mem()
    print('List of IP-cores in FPGA:-------------------')
    print(mem.ip_list)
    

    #-----------------------------------------------------------
    # infinite loop-----------press CTRL-C to exit
    #-----------------------------------------------------------

    # server socket
    port = 10001
    host = '192.168.1.103'

    sel = selectors.DefaultSelector()
     
    lsock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    lsock.bind((host, port))
    lsock.listen(1)
    print('\nServer listening on', (host, port))
    lsock.setblocking(False)
    sel.register(lsock, selectors.EVENT_READ, data=None)
    
    time.sleep(1) # wait some time until all background processes are running
      
    run_application = True
    while run_application:
        time.sleep(0.05)  # throttle the processing power, otherwise a high CPU load is created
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
                    if msg_token[0] == 'exit':
                        run_application = False
                        sel.unregister(sock)
                        sock.shutdown(1)
                        sock.close()
                        break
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
                
            




    
           
