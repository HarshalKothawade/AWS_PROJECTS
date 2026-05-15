import boto3

# Create S3 client
s3 = boto3.client('s3')

# Bucket name must be globally unique
bucket_name = "project04-bucket04"

# Create bucket
s3.create_bucket(
    Bucket=bucket_name,
    CreateBucketConfiguration={
        'LocationConstraint': 'ap-south-1'
    }
)

print(f"Bucket '{bucket_name}' created successfully!")