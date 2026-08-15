def port_check(port):
    if port in dangerous_ports:
        print('port is dangerous')
    else:
        print('port is not dangerous')


dangerous_ports = [21,23,80]

user_port = int(input("Enter a port number: "))
port_check(user_port)
