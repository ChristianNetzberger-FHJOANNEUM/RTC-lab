# -*- coding: utf-8 -*-
"""
Created on Sun Jan  3 18:55:18 2021

@author: Net
$list 800
$comment Sounding Application - Direct Memory Access 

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
 
from peripherals import Mem      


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

# wrapper functions to make use of the already existing onCmd_SetReg and onCmd_GetReg functions
def _set_register(base,regaddr,regdata):
    regaddr ='{:X}'.format(regaddr)
    regdata ='{:X}'.format(regdata)
    onCmd_SetReg(['',base,regaddr,regdata]) # list of arguments

def _get_register(base,regaddr):
    regaddr ='{:X}'.format(regaddr)
    ret = onCmd_GetReg(['',base,regaddr]) # list of arguments
    regdata = int(ret[1][0])
    return regdata


#===================================================================
# APPLICATION-Specific  COMMANDS
#===================================================================

def onCmd_Recording(args):
    print('got command:',args, 'len=',len(args))
    if len(args) >=2:
        if args[1] == 'START':
           shared_mem[0] = 1
           print('START Recording')
        if args[1] == 'STOP':
           shared_mem[0] = 0
           print('STOP Recording')
    print('Command Recording',args)
    return True,['OK']

def onCmd_ClearRecording(args):
    shared_mem[2]= 1-shared_mem[2]
    return True,['OK']
 
def onCmd_Sw_Sounding(args):
    if len(args) < 2:
        n_pulses = 3
    else:
        n_pulses = int(args[1])
    t = Thread(target=thread_sw_sounding, args=(n_pulses,))
    t.start()
    return True,['OK']

def onCmd_Hw_Sounding(args):
    if len(args) < 2:
        n_pulses = 3 # default if argument is missing
    else:
        n_pulses = int(args[1])
    t = Thread(target=thread_hw_sounding, args=(n_pulses,))
    t.start()
    return True,['OK']

def onCmd_Servo(args):
    if len(args) > 1:
        q_servo.put(args[1])
        return True,['OK']
    else:
        return True,['Missing argument']
    
#===================================================================================
#
# THREADS and PROCESSES for Application-Specific Tasks --------------------------    
#
#===================================================================================
    
def thread_sw_sounding(n_pulses):
    print('Thread:------------')
    #
    #  TODO:  Implement Software solution for the buzzer sound pulses
    #
    print( 'SW thread finished')

def thread_hw_sounding(n_pulses):
    print('Thread:------------')
    print ('send {} pulses to {}'.format(n_pulses,mem.core['regs']))
    
    shared_mem[0] = 1
    buzzer = 0
    _set_register(mem.core['regs'],0x0A,0x80000000) # reset buzzer select to fpga fsm
    _set_register(mem.core['regs'],0x12,n_pulses) # reset buzzer select to fpga fsm
    ready = 0
    time.sleep(1)
    while ready == 0:
        time.sleep(0.1)
        ready = _get_register(mem.core['regs'],0x14) 
        #print('----ready from reg0x14',ready)
    shared_mem[0] = 0
    print( 'HW thread finished')


#===================================================================================
# process grab()
#
# is a process to grab the contents of the DMA-buffer and to store them in binary files
#
# grab() communicates with the foreground-process with a queue and shared memory
# grab() parameters:
#  queue:      is a message queue to communicate with the foreground process
#  shared_mem: is an integer array shared with the foreground-process
#  zybo_dma:   is the mmap()-object to map the registers of the DMA-bridge
#
#===================================================================================

def grab(queue,shared_mem,zybo_dma):
   
    # Structure of the DMA buffer which contains audio samples---------------
    columns       = 2                            # 2 audio channels
    rows          = 0x40000                      # 256K audio samples
    sample_size   = 2                            # 2 bytes per audiosample
    mem_size      = columns*rows*sample_size     # 1 MB full buffer size
    buf_size      = mem_size//2                  # 512 KB half of total buffer
    buf_threshold = mem_size//256                # number of 128-byte bursts per half-buffer
    
    print('process grab shared memory:',shared_mem[:])
    print('mem_size={:X} ({:d})'.format,(mem_size,mem_size))
    print('bursts ={:X} ({:d})'.format(mem_size//128,mem_size//128))
    print('buf_threshold={:X} ({:d})'.format(buf_threshold,buf_threshold))

    # create mmap() object for the DMA buffer ------------------------------
    if os.name == 'posix':
        with open("/dev/mem", "r+b" ) as f:
                mem0 = mmap.mmap(f.fileno(),mem_size, offset = 0x1E000000,access=mmap.ACCESS_WRITE)
        mat0 = np.frombuffer(mem0,dtype=np.int16).reshape(rows,columns)
        m = np.ones(rows*columns,dtype='int16').reshape(rows,columns)
        mem0.write(np.ndarray.tobytes(m))    
    else:  # for Windows, create a numpy array instead of the DMA buffer
        mat0 = np.zeros((rows,columns),dtype=np.int16).reshape(rows,columns)

    #---remove old recordings in the folder ./recording -------------
    def _delete(path):
        print('Remove old recordings...')
        shutil.rmtree(path,ignore_errors = True)  # remove the folder \recording
        print('Recordings deleted...')
        try:
            if not os.path.exists(path):
                os.makedirs(path)                  # create folder\recording again
                print('created ',path)
        except:
            print('ERROR creating the path for recording')
    path = 'recording'
    _delete(path)
    
# --- initialize all variables concerning the DMA buffer recording --------            
    buffer    = buffer_q    = 0        # lower of upper half of ringbuffer
    recording = recording_q = 0        # recording on/off
    clear_bufnum = clear_bufnum_q = 0  # clear the buffer number for file save
    erase = erase_q = 0
    loop_cnt       = 0
    
    while True:
        time.sleep(0.1)  # slow down the processing load
        loop_cnt += 1

        # recording buffer number can be cleared by command via shared memory
        clear_bufnum = shared_mem[2]
        erase = shared_mem[3]
        if clear_bufnum != clear_bufnum_q:
            buf_number = 0
            print("Reset and clear Recording Bufnumber")
        clear_bufnum_q = clear_bufnum
        
        # recording is controlled via shared memory
        recording = shared_mem[0]
        if recording_q != recording:   # detect status change of recording
            if recording:
                print("START Recording Echoes")
            else:
                print("STOP Recording Echoes")
        recording_q = recording

        # check dma write pointer -----------------------------        
        wrptr = zybo_dma.get_u32(0x11)
        if (loop_cnt % 10) == 0:
            # print('wrptr = {:08X}'.format(wrptr))
            pass

        # determine wheather upper or lower half-buffer is written -----
        if wrptr < buf_threshold:
            buffer = 0
        else:
            buffer = 1

        if recording:
            #  determine transition between half-buffers ---------
            if buffer != buffer_q:
                fname = 'buf_{:04d}.npy'.format(buf_number)
                if buffer == 1:
                    np.save(path+os.path.sep+fname,mat0[:rows//2,:])
                    print('Save Low Buffer ',buf_number)
                else:
                    np.save(path+os.path.sep+fname,mat0[rows//2:,:])
                    print('Save High Buffer ',buf_number)
                buf_number += 1    
                shared_mem[1] = buf_number
               
        buffer_q    = buffer
        
        # The message queue is currently not used !!! --> serves as an example code
        if queue.qsize() < 10:
            pass
            #queue.put(wrptr)
        else:
            print (queue.qsize())
        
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
    cmd_dict['recording']   = onCmd_Recording
    cmd_dict['clear']       = onCmd_ClearRecording
    cmd_dict['sw']          = onCmd_Sw_Sounding
    cmd_dict['hw']          = onCmd_Hw_Sounding
    
   
    # Command line processor which parses the command dictionary
    cmd = CmdProcessor(cmd_dict)

    # Memory mappings for the FPGA registers ----------
    mem = Mem()
    print('List of IP-cores in FPGA:-------------------')
    print(mem.ip_list)
    

    #----------------------------------------------------------------------
    # INITIALIZE the DMA-bridge for DMA write into a buffer at 0x1E00_0000
    # 
    # The physical memory range from 0x1E00_0000 - 0x1FFF_FFFF has been excluded from
    # the Linux system memory when the Kernel was built.
    # Otherwise we would crash the Linux OS if we write DMA data into its allocated memory.
 
    _set_register(mem.core['dma'],0x8,0x1E000000) # dma base address
    _set_register(mem.core['dma'],0x9,0x1FFF)     # dma ringbuffer size in bursts
    _set_register(mem.core['dma'],0xC,0x00200010) # dma read fifo and write fifo size thresholds
    _set_register(mem.core['dma'],0xE,0x2)        # dma triggered by fifos
    _set_register(mem.core['dma'],0xF,0x00010003) # turn on write transfer

    # INITIALIZE several registers in the zybo_rtc_app -core which are related to the
    # sounding application
    _set_register(mem.core['regs'],0x1,0x5)                     # turn on leds with a default value
    _set_register(mem.core['regs'],0x4,0x00000040+ (0x3 << 12)) # mic select   & audio_in_scaler = 3 
    _set_register(mem.core['regs'],0x9,0x80000000)              # buzzer select to fpga fsm
    _set_register(mem.core['regs'],0xD,0x00000040 )             # dma_wr_sampling = native audio samples
    _set_register(mem.core['regs'],0x11,(2000<<16) + 5000)      # pulse width
    _set_register(mem.core['regs'],0x13, int(2500*1.340))       # buzzer frequency 2500hz
    _set_register(mem.core['regs'],0x15,0xFF00)                 # gpio direction to input



    # Create a queue and launch the process for grabbing the ultrasonic echoes
    shared_mem = Array('i', range(10))
    print(shared_mem[:])
    
    # create queue and launch the DMA data grabber process
    q = Queue()
    p = Process(target=grab, args=(q,shared_mem,mem.ip_mmap[mem.core['dma']])) 
    p.start()
    
    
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
                
            




    
           
