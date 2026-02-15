import time
import nmap

scan = nmap.PortScanner()

print("Welcome to basic nmap scanner python")
time.sleep(0.5)
ports = "1-1000"
ip = input("Enter the ip address: ")
print(f"Target ip address {ip}")

print("<---------------------------------------->")
time.sleep(0.5)

#option
opt = int(input("""Select scan option
1. TCP
2, UDP
3. DEFAULT 
Select: """))

#Error handling
if opt < 4:
    print(f"You have selected scan {opt}")
    
else:
    print("Something went wrong")

print("<---------------------------------------->")

#Conditional statement  
if opt == 1:
    print(f"Ip status {ip}")
    print(f"Scanning ip {ip} in ports {ports}...")
    result = scan.scan(ip, ports, arguments='-sT')

elif opt == 2:
    print(f"Ip status {ip}")
    print(f"Scanning ip {ip} in ports {ports}...")
    result = scan.scan(ip, ports, arguments='-sU')

elif opt == 3:
    print(f"Ip status {ip}")
    print(f"Scanning ip {ip} in ports {ports}...")
    result = scan.scan(ip, ports,)
    
else:
    print("Something went wrong")

#Result

print("<---------------------------------------->")
print(f'The result of scan in {ip}')
print(result)

print("Successful scan")
