# -*- coding: utf-8 -*-
"""
Created on Sun Jan  3 18:55:18 2021

@author: Net
$list 500
$comment TCP/IP server - Multi-Threading - MIC audio analysis

"""

import time,os,platform
import shutil
import numpy as np
from threading import Thread

# import multiprocessing for processes, queues and socket connections
from multiprocessing import Process, Queue, Value, Array
from multiprocessing.connection import Listener, Client

import matplotlib
if os.name == 'posix':
    matplotlib.use('TkAgg')
from matplotlib import pyplot as plt 

import peripherals 
from peripherals import Mem, Display, Led, Button, Slider, Buzzer, LuxMeter, Mic
      
import socket
import types
import selectors
import mmap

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

#===================================================================
# APPLICATION-Specific  COMMANDS
#===================================================================

def onCmd_SetDisplay(args):
    print('Command display')
    if len(args) >= 1:
        val = int(args[1])   
        display.set(val)        
        return True, ['OK']
    else:
        return True,['ERROR']
        
def onCmd_SetLed(args):
    print('Command led')
    if len(args) >= 1:
        val = int(args[1])   
        led.set(val)        
        return True, ['OK']
    else:
        return True,['ERROR']

def onCmd_GetButton(args):
    print('Command get button')
    if len(args) >= 1:
        val = button.get()
        val = str(val)        
        return True, [val]
    else:
        return True,['ERROR']
        
def onCmd_GetSlider(args):
     print('Command getslider')
     if len(args) >= 1:
         val = slider.get()
         val = str(val)        
         return True, [val]
     else:
         return True,['ERROR']

def onCmd_SetBuzzer(args):
    print('Command led')
    if len(args) >= 1:
        q_buzzer.put(args[1])
        return True, ['OK']
    else:
        return True,['ERROR']

def onCmd_Mic(args):
    print('Command mic')
    if len(args) >= 1:
        q_mic.put(args[1])
        return True, ['OK']
    else:
        return True,['ERROR']
          

#===================================================================================
#
# THREADS and PROCESSES for Application-Specific Tasks --------------------------    
#
#===================================================================================
    
def thread_buzzer(queue):
    print('Buzzer Thread started...')
    buzzer.set_state(True)  # buzzer multiplexer
    buzzer_state = False
    while True:
        time.sleep(0.001)
        if queue.qsize():
            cmd = queue.get()
            if cmd.upper() == 'ON':
                buzzer_state = True
            elif cmd.upper() == 'OFF':
                buzzer_state = False
        if buzzer_state:
             buzzer.toggle()

def thread_mic(queue):
    print('MIC Thread started...')
    plot_mic = False
    sample_nr = 0
    samples = []
    while True:
        if queue.qsize():
            cmd = queue.get()
            if cmd.upper() == 'PLOT':
                plot_mic = True
                sample_nr = 0
                print('MIC thread plot')
        sound = mic.get()
        if plot_mic:
            if sample_nr == 1000:
                print(samples[:100])
                plt.plot(samples)
                plt.show()
                plot_mic = False
                samples = []
            else:
                samples.append(sound)
                sample_nr += 1
        #print(sound)
        time.sleep(0.01)
    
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
    cmd_dict['getreg']      = onCmd_GetReg
    cmd_dict['setreg']      = onCmd_SetReg
    cmd_dict['getregn']     = onCmd_GetRegN
    cmd_dict['display']     = onCmd_SetDisplay
    cmd_dict['led']         = onCmd_SetLed
    cmd_dict['buzzer']      = onCmd_SetBuzzer
    cmd_dict['button']      = onCmd_GetButton
    cmd_dict['slider']      = onCmd_GetSlider
    cmd_dict['mic']         = onCmd_Mic
    
   
    # Command line processor which parses the command dictionary
    cmd = CmdProcessor(cmd_dict)

    # Memory mappings for the FPGA registers ----------
    mem = Mem()
    print('List of IP-cores in FPGA:-------------------')
    print(mem.ip_list)
 
    #=======================================================================
    # APPLICATION Specific Code
    #=======================================================================

    shadow_regs    = [0]*32
    # instantiate display object, pass mmap-object and display reg address
    display = Display(mem.ip_mmap['83C10000'],shadow_regs,reg_addr = 0x1A, bcd_mode = True )
    display.set(1234)

    led = Led(mem.ip_mmap['83C10000'],shadow_regs,reg_addr = 0x01, reg_slice = (0,3))
    led.set(0xC)

    button = Button(mem.ip_mmap['83C10000'],shadow_regs,reg_addr = 0x00, reg_slice = (0,3), button_number = -1)    
    print('Button state: ',button.get())
    slider = Slider(mem.ip_mmap['83C10000'],shadow_regs,reg_addr = 0x00, reg_slice = (4,7), slider_number = -1)    
    print('Slider state: ',slider.get())

    buzzer   = Buzzer(mem.ip_mmap['83C10000'],shadow_regs,reg_addr = 0x09)
    q_buzzer = Queue()
    t        = Thread(target=thread_buzzer, args=(q_buzzer,))
    t.start()

    mic = Mic(mem.ip_mmap['83C10000'],shadow_regs,mic_reg_addr = 0x04, dsp_reg_addr = 0x1C) 
    q_mic = Queue()
    mic_thread = Thread(target=thread_mic, args=(q_mic,))
    mic_thread.start()
    
    
    # ------------------------------------------------------------
    #  TODO: add objects for luxmeter and microphone
    #    
    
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
                
            




    
           
