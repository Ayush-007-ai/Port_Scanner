import socket
import threading
target=input("Enter ip address to scan:")

def scan_port(port):
    s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    s.settimeout(0.5)
    result=s.connect_ex((target,port))
    if result==0:
        print(f"Port {port} is open")

    s.close()

for ports in range(1,1025):
    thread=threading.Thread(target=scan_port,args=(ports,))


    thread.start() 