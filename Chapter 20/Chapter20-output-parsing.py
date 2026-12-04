from netmiko import ConnectHandler

device = {
    "device_type": "cisco_ios",
    "host": "192.168.1.10",
    "username": "admin",
    "password": "password",
}

connection = ConnectHandler(**device)
output = connection.send_command("show ip interface brief", use_textfsm=True)
connection.disconnect()

# Parsed output is a list of dictionaries
for interface in output:
    print(f"Interface: {interface['intf']} | IP: {interface['ipaddr']} | Status: {interface['status']}")
