import base64

# Define your credentials
username = 'admin'
password = 'Cisco123'

# Create the string format username:password
credentials = f"{username}:{password}"

# Encode the string to bytes, then base64 encode, then decode back to string
token_bytes = base64.b64encode(credentials.encode('utf-8'))
token_string = token_bytes.decode('utf-8')

# Construct the full header value
auth_header = f"Basic {token_string}"

print(f"Original Credentials: {credentials}")
print(f"Base64 Token: {token_string}")
print(f"Final Header Value: {auth_header}")

# --- Example API endpoints ---
# Basic Auth (RESTCONF):
#   GET https://192.168.1.1/restconf/data/ietf-interfaces:interfaces
#   Authorization: Basic YWRtaW46Q2lzY28xMjM=

# API Key (Meraki):
#   GET https://api.meraki.com/api/v1/organizations
#   X-Cisco-Meraki-API-Key: 6bec40cf957de430a6f1f2baa056b99a4fac9ea0

# Token-based (DNA Center):
#   POST https://dnac.example.com/dna/system/api/v1/auth/token
#   Authorization: Basic YWRtaW46Q2lzY28xMjM=
#   Then use returned token:
#   GET https://dnac.example.com/dna/intent/api/v1/network-device
#   X-Auth-Token: eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9...
