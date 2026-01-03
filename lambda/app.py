import json
import os
import cv2
import boto3
from src.pipeline import run_pipeline

s3 = boto3.client("s3")

BUCKET_NAME = os.environ["BUCKET_NAME"]
CASCADE_PATH = "haarcascades/haarcascade_frontalface_default.xml"

def handler(event, context):
    try:
        print("Received event:", json.dumps(event))

        record = event["Records"][0]
        bucket = record["s3"]["bucket"]["name"]
        key = record["s3"]["object"]["key"]

        # Process only uploads/
        if not key.startswith("uploads/"):
            print("Ignoring file:", key)
            return {"statusCode": 200}

        input_path = "/tmp/input.jpg"
        output_path = "/tmp/output.jpg"

        # Download image
        s3.download_file(bucket, key, input_path)

        # Run OpenCV pipeline
        result = run_pipeline(
            image_path=input_path,
            cascade_path=CASCADE_PATH,
            output_path=output_path
        )

        # Upload result
        output_key = key.replace("uploads/", "outputs/")
        s3.upload_file(output_path, BUCKET_NAME, output_key)

        return {
            "statusCode": 200,
            "body": json.dumps(result)
        }

    except Exception as e:
        print("ERROR:", str(e))
        raise
