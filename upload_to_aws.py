import boto3

s3 = boto3.client("s3")

s3.upload_file(
    r"C:\Users\dawud\OneDrive\Python Projects\student.txt",  # full path to my file
    "my-student-files",    # your bucket name
    "student.txt"         # what to call it in AWS
)

print("File uploaded successfully!")