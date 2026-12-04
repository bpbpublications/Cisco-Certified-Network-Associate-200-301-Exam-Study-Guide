from netmiko import ConnectHandler, NetmikoTimeoutException, NetmikoAuthenticationException

device = {
    "device_type": "cisco_ios",
    "host": "192.168.1.10",
    "username": "admin",
    "password": "wrong_password",
}

try:
    connection = ConnectHandler(**device)
    output = connection.send_command("show ip interface brief")
    print(output)
    connection.disconnect()
except NetmikoAuthenticationException:
    print("Authentication failed for device:", device["host"])
except NetmikoTimeoutException:
    print("Connection timed out for device:", device["host"])
except Exception as e:
    print(f"An unexpected error occurred: {e}")
