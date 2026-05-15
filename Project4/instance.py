import boto3

ec2 = boto3.resource('ec2', region_name='ap-south-1')

instances = ec2.create_instances(
    ImageId='ami-0f5ee92e2d63afc18',
    MinCount=1,
    MaxCount=1,
    InstanceType='t3.micro',
    KeyName='automationkey',
    TagSpecifications=[
        {
            'ResourceType': 'instance',
            'Tags': [
                {
                    'Key': 'Name',
                    'Value': 'Project04-instance'
                }
            ]
        }
    ]
)

instance = instances[0]

print(f"EC2 Instance launched! ID: {instance.id}")