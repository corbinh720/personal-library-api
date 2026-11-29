# Personal Library API

## Project Overview
The Personal Library API is a RESTful application developed using Python, FastAPI, and SQLite. It allows users to manage a personal book collection through API endpoints and a command-line interface.

## Features
- Add, retrieve, update, and delete books.
- Search books by author.
- Filter books by publication year.
- Retrieve external book information.
- Store book records using SQLite.
- Back up the database to Amazon S3.

## Technologies Used
- Python
- FastAPI
- SQLite
- Typer
- Postman
- AWS S3
- Boto3

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Start the API

```bash
uvicorn main:app --reload
```

## Command-Line Client

```bash
python client.py --help
python client.py list
python client.py get 1
python client.py search "George Orwell"
python client.py filter-year 1900 1960
```

## AWS S3 Backup

The SQLite database was successfully uploaded to Amazon S3 using Boto3.

Bucket: `corbin-personal-library-backup`

Backup location: `backups/library.db`

To perform a backup with valid AWS credentials:

```bash
python backup_s3.py
```

AWS credentials must be configured locally and must never be committed to GitHub.

## Testing

The API was successfully tested using Postman and the command-line client. The database backup was also verified through the AWS S3 console.

## Conclusion

The project demonstrates REST API development, database management, command-line interaction, and cloud storage integration.