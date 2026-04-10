AWS S3 File Upload with Boto3
This Python-based utility demonstrates how to programmatically interact with AWS S3 using the Boto3 SDK. It focuses on the core functionality of connecting to a cloud provider and automating the file transfer process from a local environment to an S3 bucket.
🚀 Key Features
AWS Integration: Establishes a secure connection to AWS services via Boto3.

Automated Uploads: Streamlines the process of moving local data to cloud storage.

Verification: Provides confirmation logs to ensure successful object placement.

🧠 Project Insights
This project served as a foundational exercise in Infrastructure as Code (IaC) and cloud automation, covering:

Configuring the AWS CLI with IAM credentials and regional settings.

Implementing error handling and session management in Python.

Understanding S3 object storage concepts (Buckets, Keys, and Permissions).

🛠️ Technologies Used
Python: The core programming logic.

Boto3: The AWS SDK for Python.

AWS S3: Scalable storage in the cloud.

🚦 Getting Started
Prerequisites
Ensure you have Python installed and an active AWS account with an IAM user possessing S3PutObject permissions.

Installation & Setup
Install the Boto3 library:

Bash
pip install boto3
Configure your AWS credentials:
Run the following command and enter your Access Key ID, Secret Access Key, and default region (e.g., us-east-1):

Bash
aws configure
Running the Script
Execute the program to begin the upload process:

Bash
python upload_to_aws.py
