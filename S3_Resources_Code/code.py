import boto3


session = boto3.Session(
    aws_access_key_id=AWS_ACCESS_KEY_ID,
    aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
    region_name=AWS_REGION,
)
client = session.client("s3")
s3 = session.resource("s3")

for b in client.list_buckets()["Buckets"]:
    print(b["Name"], b["CreationDate"])

for b in s3.buckets.all():
    print(b.name, b.creation_date)

if BUCKET_NAME not in [b.name for b in s3.buckets.all()]:
    if AWS_REGION == "us-east-1":
        s3.create_bucket(Bucket=BUCKET_NAME)
    else:
        s3.create_bucket(
            Bucket=BUCKET_NAME,
            CreateBucketConfiguration={"LocationConstraint": AWS_REGION},
        )
bucket = s3.Bucket(BUCKET_NAME)

with open("software-huebner-jack.txt", "w") as f:
    f.write("This is a text file for upload.")
bucket.upload_file(Filename="software-huebner-jack.txt", Key="software-huebner-jack")

for obj in bucket.objects.all():
    print(obj.key, obj.size, obj.last_modified)

bucket.download_file(Filename="software-huebner-jack.txt", Key="software-huebner-jack")
with open("software-huebner-jack.txt") as f:
    print(f.read())

print(list(bucket.objects.filter(Prefix="another")))
print(list(bucket.objects.filter(Prefix="asdfd")))
