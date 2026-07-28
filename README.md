# Port-Scanner-

My first project stepping into cybersecurity, a Python-based port scanner that checks for open ports on a target machine while connected to a network.

## How It Works
1. User enters the target's IP address
2. User enters a start port and end port (the range to scan)
3. The script scans each port in that range
4. For every open port, it prints the port number and identifies the associated service (e.g., HTTP, FTP, SSH)

## Development Process
This project was built iteratively — starting with basic port scanning and progressively adding features: service name detection, input validation, and error handling.

## What I Learned
- How TCP connections work at a socket level
- The difference between an open, closed, and filtered port
- Why context matters for security findings (e.g., an open port on a local machine isn't automatically a risk — it depends on exposure)

## Disclaimer
This tool is for educational use and testing on networks/devices you own or have permission to scan.
