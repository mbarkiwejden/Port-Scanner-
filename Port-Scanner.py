import socket

known_ports = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3389: "RDP"
}

target = input("Enter target IP: ")
start_port = int(input("Enter start port: "))
end_port = int(input("Enter end port: "))

print (f"\nScanning {target} from port {start_port} to {end_port}...\n")

open_ports =[]

try:
    for port in range(start_port, end_port + 1):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)
        result = s.connect_ex((target, port))
        
        if result == 0:
            service = known_ports.get(port, "Unknown")
            print(f"Port {port} is OPEN ({service})")
            open_ports.append(port)
        s.close()
        
    print(f"\nScan complete. {len(open_ports)} open port(s) found. ")

except socket.gaierror:
    print("Error: Invalid IP address or hostname.")
except KeyboardInterrupt:
    print("\nScan stopped by user.")