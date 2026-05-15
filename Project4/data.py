import boto3

ec2 = boto3.resource('ec2', region_name='ap-south-1')

user_data_script = """#!/bin/bash
yum update -y
yum install -y nginx
systemctl start nginx
systemctl enable nginx
"""

instances = ec2.create_instances(
    ImageId='ami-0f5ee92e2d63afc18',
    MinCount=1,
    MaxCount=1,
    InstanceType='t3.micro',
    KeyName='automationkey',
    UserData=user_data_script,
    TagSpecifications=[
        {
            'ResourceType': 'instance',
            'Tags': [
                {'Key': 'Name', 'Value': 'AutoWebServer'}
            ]
        }
    ]
)

instance = instances[0]

print(f"EC2 launched with Web Server! ID: {instance.id}")