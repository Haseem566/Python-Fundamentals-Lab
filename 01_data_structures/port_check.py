DANGEROUS_PORTS = [21, 23, 80]


def is_dangerous(port):
    # Return True if the port is in the dangerous list
    return port in DANGEROUS_PORTS


def main():
    user_input = input("Enter a port number: ").strip()
    try:
        user_port = int(user_input)
    except ValueError:
        print("Invalid input: please enter a whole number (e.g. 80).")
        return

    if user_port < 0 or user_port > 65535:
        print("Invalid port: port numbers must be between 0 and 65535.")
        return

    if is_dangerous(user_port):
        print(f"Port {user_port} is dangerous")
    else:
        print(f"Port {user_port} is not dangerous")


if __name__ == "__main__":
    main()
