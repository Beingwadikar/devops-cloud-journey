import boto3

session = boto3.Session(profile_name="readonly", region_name="ap-south-1")
ec2 = session.client("ec2")

response = ec2.describe_instances()
reservations = response.get("Reservations", [])

print(f"Found {len(reservations)} reservation(s) in ap-south-1:")
for res in reservations:
    for inst in res.get("Instances", []):
        print(f"  - {inst['InstanceId']} | {inst['InstanceType']} | {inst['State']['Name']}")
