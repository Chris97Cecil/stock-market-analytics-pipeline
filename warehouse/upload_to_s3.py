import boto3
import os

BUCKET_NAME = "chris-stock-market-data-lake"
LOCAL_FOLDER = "/opt/airflow/data"


def upload_latest_file():
    s3 = boto3.client("s3")

    files = os.listdir(LOCAL_FOLDER)
    csv_files = [f for f in files if f.endswith(".csv")]

    if not csv_files:
        raise FileNotFoundError(f"No CSV files found in {LOCAL_FOLDER}")

    latest_file = max(csv_files)
    file_path = os.path.join(LOCAL_FOLDER, latest_file)

    print(f"Uploading {latest_file} to S3...")

    s3.upload_file(file_path, BUCKET_NAME, f"raw/{latest_file}")

    print("Upload successful!")


if __name__ == "__main__":
    upload_latest_file()