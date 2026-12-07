# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

import paramiko,os

# ZYBO login information and IP address
username = 'debian'
password = 'debian'
server = '192.168.1.103'

# create ssh session, no local credentials shall be used
ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

# create ssh connection to the ZYBO
ssh.connect(server, username=username, password=password)

# run shell command and return the console output
def cmd(cmd_to_execute):
    ssh_stdin, ssh_stdout, ssh_stderr = ssh.exec_command(cmd_to_execute)
    opt = ssh_stdout.readlines()
    opt = "".join(opt)
    return opt

# demonstrate various shell commands
print(cmd('ls -la'))
print(cmd('pwd'))
print(cmd('ls -la py_zybo'))
print(cmd('pwd'))
print(cmd('echo debian | sudo -S ls /boot'))
print(cmd('echo debian | sudo -S ifconfig -a'))
print(cmd('echo debian | sudo -S ps -ax'))

# Example: open an sftp session and upload this script 'ssh_client.py' to the rtc_lab3 folder on the ZYBO
#          then copy this fileto the SD-card boot partition. Thsi requires superuser privileges !
#          list the directory on the boot partition

sftp = ssh.open_sftp()
print('Current work directory on the PC:',os.getcwd())
localpath = 'ssh_client.py'
remotepath = 'rtc_lab3/ssh_client.py'
sftp.put(localpath, remotepath)
sftp.close()
print(cmd('echo debian | sudo -S cp rtc_lab3/ssh_client.py /boot/ssh_client.py'))
print('\n----Directory listing of the SD-Card Boot Partition:-----------------')
print(cmd('echo debian | sudo -S ls /boot'))
ssh.close()

import time
while True:
    time.sleep(1)
