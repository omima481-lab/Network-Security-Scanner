import nmap
scanner = nmap.PortScanner()
target = input("Enter target IP or network range: ")
scanner.scan(target, '1-1024')
for host in scanner.all_hosts():
    print(f"\nHost: {host}")
    print(f"State: {scanner[host].state()}")

    for proto in scanner[host].all_protocols():
        print(f"Protocol: {proto}")
        ports = scanner[host][proto].keys()

        for port in ports:
            state = scanner[host][proto][port]['state']
            print(f"Port {port}: {state}")
