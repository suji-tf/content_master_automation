# aws_util.py
import boto3
import json


def get_aws_secret(secret_name: str, region_name: str = "eu-west-1"):
    client = boto3.client("secretsmanager", region_name=region_name)
    response = client.get_secret_value(SecretId=secret_name)
    if "SecretString" in response:
        return json.loads(response["SecretString"])
    else:
        raise Exception("Secret not found or is binary")
