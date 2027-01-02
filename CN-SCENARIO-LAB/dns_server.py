import socket

records = {
    "library.college.local": "232.158.1.20",
    "portal.college.local": "232.158.1.21",
    "lab.college.local": "232.158.1.22",
    "mail.college.local": "232.158.1.23",
    "www.college.local": "232.158.1.24"
}

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(("127.0.0.1", 5232))

print("DNS server running...")

while True:
    data, addr = s.recvfrom(1024)
    name = data.decode().strip().lower()

    ip = records.get(name, "Domain not found")

    print("Domain received:", name)
    print("IP address:", ip)

    s.sendto(ip.encode(), addr)