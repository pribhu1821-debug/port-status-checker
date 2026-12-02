"""
Port Status Checker
Usage:
    python port_checker.py                      -> interactive mode
    python port_checker.py 80                   -> checks port 80 on localhost
    python port_checker.py 443 example.com      -> checks port 443 on example.com
"""

import socket
import sys


def check_port(host: str, port: int, timeout: float = 2.0) -> str:
    try:
        ip = socket.gethostbyname(host)
    except socket.gaierror:
        return f"ERROR: Could not resolve host '{host}'"

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        result = sock.connect_ex((ip, port))
        if result == 0:
            return "OPEN"
        return "CLOSED"
    except socket.timeout:
        return "CLOSED (timed out / filtered by firewall)"
    except OSError as e:
        return f"ERROR: {e}"
    finally:
        sock.close()


def get_service_name(port: int) -> str:
    try:
        return socket.getservbyport(port, "tcp")
    except OSError:
        return "unknown"


def read_port(text: str) -> int:
    try:
        port = int(text.strip())
    except ValueError:
        raise ValueError("Port must be a whole number")
    if not 0 <= port <= 65535:
        raise ValueError("Port must be between 0 and 65535")
    return port


def main() -> None:
    print("=== Port Status Checker ===")

    if len(sys.argv) >= 2:
        try:
            port = read_port(sys.argv[1])
        except ValueError as e:
            print(f"Invalid port: {e}")
            sys.exit(1)
        host = sys.argv[2] if len(sys.argv) >= 3 else "localhost"
    else:
        host = input("Enter host/IP (press Enter for localhost): ").strip() or "localhost"
        while True:
            try:
                port = read_port(input("Enter port number (0-65535): "))
                break
            except ValueError as e:
                print(f"Invalid input: {e}. Please try again.")

    print(f"\nChecking {host}:{port} ({get_service_name(port)}) ...")
    status = check_port(host, port)
    if status.startswith("ERROR"):
        print(f"Result: {status}")
    else:
        print(f"Result: Port {port} on {host} is {status}")


if __name__ == "__main__":
    main()
