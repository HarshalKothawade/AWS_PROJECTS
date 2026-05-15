import boto3

# Create EC2 client
ec2 = boto3.client('ec2', region_name='ap-south-1')

key_name = "automationkey"

# Create key pair
response = ec2.create_key_pair(KeyName=key_name)

# Get private key
private_key = response['KeyMaterial']

# Save to .pem file
with open(f"{key_name}.pem", "w") as file:
    file.write(private_key)

print(f"Key pair '{key_name}' created and saved as {key_name}.pem")