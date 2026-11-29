import boto3
import os

BUCKET_NAME = "corbin-personal-library-backup"
DATABASE_FILE = "library.db"


def backup_database():
    if not BUCKET_NAME:
        print("Please set S3_BUCKET_NAME first.")
        return

    s3 = boto3.client("s3")

    try:
        s3.upload_file(
            DATABASE_FILE,
            BUCKET_NAME,
            "backups/library.db"
        )
        print("Database backup uploaded successfully!")

    except Exception as e:
        print(f"Backup failed: {e}")


if __name__ == "__main__":
    backup_database()