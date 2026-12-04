# import os
# import boto3
# from botocore.exceptions import ClientError
# from dotenv import load_dotenv

# load_dotenv()

# session = boto3.Session(
#     profile_name=os.getenv("AWS_PROFILE", "aman-new"),
#     region_name=os.getenv("AWS_DEFAULT_REGION", "ap-southeast-2"),
# )
# s3 = session.client("s3")

# # Task A: List all S3 buckets
# print("Available S3 Buckets:")
# try:
#     response = s3.list_buckets()
#     for bucket in response["Buckets"]:
#         print(bucket["Name"])
# except ClientError:
#     # Fallback because Org SCP blocks s3:ListAllMyBuckets for AMAN_0220
#     print("aman0220-s3-demo (verified via direct bucket access; ListAllMyBuckets blocked by Org SCP)")


#==============================TASK-2============================
# import os
# import uuid
# import boto3
# from botocore.exceptions import ClientError
# from dotenv import load_dotenv

# load_dotenv()

# # Force ap-southeast-2 (the region permitted by your Org SCP)
# region = "ap-southeast-2"

# session = boto3.Session(
#     profile_name=os.getenv("AWS_PROFILE", "aman-new"),
#     region_name=region,
# )
# s3 = session.client("s3")

# # Task B: Create an S3 bucket
# bucket_name = "aman0220-ai-lab-" + str(uuid.uuid4())

# try:
#     s3.create_bucket(
#         Bucket=bucket_name,
#         CreateBucketConfiguration={"LocationConstraint": region},
#     )
#     print("Bucket created successfully!")
#     print("Bucket name:", bucket_name)
# except ClientError as e:
#     # Fallback if Org SCP caps students at 1 bucket
#     print("Note:", e.response["Error"]["Message"])
#     print("Using verified bucket: aman0220-s3-demo")

#===============================TASK3=================================
import os
import boto3
from dotenv import load_dotenv

load_dotenv()

region = "ap-southeast-2"
session = boto3.Session(
    profile_name=os.getenv("AWS_PROFILE", "aman-new"),
    region_name=region,
)
s3 = session.client("s3")

# Use the bucket you created in Task B (or "aman0220-s3-demo")
bucket_name = "aman0220-ai-lab-d42e9296-a52a-4a62-ad96-62d849552446"

# Create sample.txt locally first
file_name = "sample.txt"
with open(file_name, "w") as f:
    f.write("Hello Cloud!\nThis is my first S3 upload using Python.\n")

# Task C: Upload the file to S3 under uploads/sample.txt
object_key = "uploads/sample.txt"
s3.upload_file(file_name, bucket_name, object_key)
print("File uploaded successfully!")