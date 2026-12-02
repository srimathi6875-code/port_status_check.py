import socket


def check_port_status(host, port, timeout=2.0):
  with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
    sock.settimeout(timeout)
    result = sock.connect_ex((host, port))
    return result == 0


def get_service_name(port):
  try:
    return socket.getservbyport(port, "tcp")
  except OSError:
    return "Unknown service"


if __name__ == "__main__":
  target_host = input("Enter target host (press Enter for 127.0.0.1): ").strip()
  if not target_host:
    target_host = "127.0.0.1"

  try:
    port_number = int(input("Enter port number (1-65535): ").strip())
    if not (1 <= port_number <= 65535):
      print("Invalid port number. Please enter a value between 1 and 65535.")
    else:
      print(f"\nScanning {target_host} on port {port_number}...")
      is_open = check_port_status(target_host, port_number)
      service = get_service_name(port_number)

      if is_open:
        print(f"Status: OPEN (Service: {service})")
      else:
        print(f"Status: CLOSED or FILTERED (Service: {service})")

  except ValueError:
    print("Invalid input. Please enter a numeric port number.")
  except socket.gaierror:
    print(f"Error: Could not resolve hostname '{target_host}'.")
