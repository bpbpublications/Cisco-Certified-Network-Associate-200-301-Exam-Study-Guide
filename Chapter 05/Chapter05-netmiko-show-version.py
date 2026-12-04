from netmiko import ConnectHandler

# Device connection details
cisco_device = {
    'device_type': 'cisco_ios',
    'host': 'your_device_ip',  # Replace with your device's IP address
    'username': 'your_username',  # Replace with your device's username
    'password': 'your_password',  # Replace with your device's password
    'port': 22,  # SSH port, default is 22
}

try:
    # Establish SSH connection
    net_connect = ConnectHandler(**cisco_device)
    # Execute the show version command
    output = net_connect.send_command("show version")
    # Print the output
    print(output)
    # Disconnect from the device
    net_connect.disconnect()

except Exception as e:
    print(f"An error occurred: {e}")
