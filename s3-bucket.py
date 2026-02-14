<<<<<<< HEAD

=======
import boto3
s3 = boto3.client("s3")
s3.upload_file("hello.txt", "wanji-backetprojecket1", "hello.txt")
print ("Uploaded!")

created = s3_list_objects_v2(Bucket ="wanji-backetprojecket1")
for file in created ["Contents"] :
    print(file["key"])

s3.download_file("wanji-backetprojecket1", "hello.txt", "hello_copy.text")
print("Download!")   

s3.delete_object(Bucket="your-bucket-name", Key="hello.txt")
print("Deleted!")
>>>>>>> 5f04f6b (S3 Bucket- boto3 project)
