from netmiko import ConnectHandler

device = {
    "device_type": "cisco_ios",
    "host": "192.168.1.10",
    "username": "admin",
    "use_keys": True,
    "key_file": "/path/to/private/key"
}

connection = ConnectHandler(**device)
print(connection.send_command("show version"))
connection.disconnect()
