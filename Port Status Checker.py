# Port Status Checker
import socket
from datetime import datetime

print("=" * 50)
print("        PORT STATUS CHECKER")
print("=" * 50)

target = input("Enter Website or IP: ")

try:
    target_ip = socket.gethostbyname(target)
except socket.gaierror:
    print("Invalid Host!")
    exit()

print(f"\nScanning: {target}")
print(f"IP Address: {target_ip}")

start = datetime.now()

ports = [20,21,22,23,25,53,80,110,135,139,143,443,445,3306,3389,8080]

print("\nScanning...\n")

for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)

    result = s.connect_ex((target_ip, port))

    if result == 0:
        print(f"🟢 Port {port} : OPEN")
    else:
        print(f"🔴 Port {port} : CLOSED")

    s.close()

end = datetime.now()

print("\nScan Completed")
print("Time Taken:", end - start)
