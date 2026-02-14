S3 Bucket - boto3 Biginner Project

Upload, list, download, and delete files on AWS S3 using Python.

### setup
Install dependencies:
```bash
pip install boto3
pip install awscli

## Connect to AWS Free tier
```bash
aws configure
# NB once your enter aws configure (Enter your Access Key, Secret Key, region (us-east-1), and press Enter for the last one.)

## Create a test  file
```bash
echo "Hello from wanji" > hello.txt

## Update bucket name in s3-bucket.py
"wanji-backetprojecket1"

## Run
```bash
python s3-bucket.py

## Expected output
Uploaded!
hello.txt
Downloaded!
Deleted!

#### Run Locally
clone the project

git clone https://github.com/wanji-cloudk/boto3-aws-project1.git

### Authers:
This project is developed by(https://www.github.com/wanji-cloudk)

## License

This project is licensed under the Apache 2.0 License - see the [LICENSE](LICENSE) file for details.

### Contributing:
You are always welcome to contribute to this project and kindly submit a pull requst to any improment you've made,Your input can help make the S3 Bucket - boto3 Biginner Project even better for users.
