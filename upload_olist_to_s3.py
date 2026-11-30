from pathlib import Path
import boto3

BUCKET_NAME = "ecommerce-databricks-lakehouse-olist"  # Replace with your S3 bucket name
LOCAL_DIR = Path("data/raw")
S3_PREFIX = "bronze/olist"


def main() -> None:
    s3 = boto3.client("s3")
    csv_files = sorted(LOCAL_DIR.glob("*.csv"))

    if not csv_files:
        raise FileNotFoundError(f"No CSV files found in {LOCAL_DIR.resolve()}")

    for csv_path in csv_files:
        s3_key = f"{S3_PREFIX}/{csv_path.name}"
        print(f"Uploading {csv_path} -> s3://{BUCKET_NAME}/{s3_key}")
        s3.upload_file(Filename=str(csv_path), Bucket=BUCKET_NAME, Key=s3_key)

    print(f"Uploaded {len(csv_files)} CSV file(s) successfully.")


if __name__ == "__main__":
    main()