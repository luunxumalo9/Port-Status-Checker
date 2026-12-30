"""Port status checker (skeleton). Complete the TODOs.
Use ONLY on 127.0.0.1 or scanme.nmap.org (see permission_and_ethics.md).
"""
import socket

MAX_PORTS = 100


def parse_ports(text):
    """'8000' -> [8000]; '20-25' -> [20, 21, 22, 23, 24, 25]. Raises ValueError with a clear message."""
    text = text.strip()
    if "-" in text:
        start, end = (int(x) for x in text.split("-", 1))
    else:
        start = end = int(text)
    if start < 1 or end > 65535:
       raise ValueError("ports must be from 1 to 65535")
    if start > end:
       raise ValueError("start must not be bigger than end")
    if end - start + 1 > MAX_PORTS:
       raise ValueError(f"at most {MAX_PORTS} ports at a time")
    return list(range(start, end + 1))


def check_port(host, port, timeout=1.0):
    """Return True if a TCP connection to (host, port) succeeds."""
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(timeout)
    result = s.connect_ex((host, port))
    s.close()
    return result == 0
def main():
    host = input("Host (127.0.0.1 or scanme.nmap.org): ").strip()
    try:
        ports = parse_ports(input("Port or range (e.g. 8000 or 20-25): "))
    except ValueError as err:
        print("Invalid port (port must be 1-65535):", err)
        return
    try:
        socket.gethostbyname(host)
    except socket.gaierror:
        print("cannot resolve host:",  host)
        return
    for port in ports:
        print(f"{host}:{port}", "Open" if check_port(host, port) else "Closed")


if __name__ == "__main__":
    main()
