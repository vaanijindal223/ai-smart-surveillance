import boto3
import json
import os
from datetime import datetime


# AWS Clients
s3 = boto3.client("s3")
dynamodb = boto3.resource("dynamodb")
sns = boto3.client("sns")


# CONFIG
BUCKET_NAME = "ai-smart-surveillance-images"
TABLE_NAME = "SurveillanceIncidents"
TOPIC_ARN = " arn:aws:sns:ap-south-1:142829836733:surveillance-alerts"   


table = dynamodb.Table(TABLE_NAME)


def upload_to_s3(image_path):

    file_name = os.path.basename(image_path)

    s3.upload_file(image_path, BUCKET_NAME, file_name)

    return file_name


def save_to_dynamodb(data, image_name):

    item = {
        "incident_id": str(datetime.now().timestamp()),
        "time": datetime.now().isoformat(),
        "person_count": data["person_count"],
        "loitering": data["loitering"],
        "image": image_name
    }

    table.put_item(Item=item)


def send_sns_alert(data):

    message = f"""
    🚨 AI Surveillance Alert

    Persons Detected: {data['person_count']}
    Loitering: {data['loitering']}
    Time: {datetime.now()}
    """

    sns.publish(
        TopicArn="arn:aws:sns:ap-south-1:142829836733:surveillance-alerts",
        Message=message,
        Subject="Security Alert"
    )


def process_incident():

    with open("shared/incident.json") as f:
        data = json.load(f)

    image_path = "shared/incident.jpg"

    image_name = upload_to_s3(image_path)

    save_to_dynamodb(data, image_name)

    send_sns_alert(data)

    print("✅ Incident processed successfully")


if __name__ == "__main__":
    image = "shared/incident.jpg"
    json_file = "shared/incident.json"

    with open(json_file) as f:
        data = json.load(f)

    s3_key = upload_to_s3(image)
    save_to_dynamodb(data, s3_key)
    send_sns_alert(data)

    print("Pipeline completed")
