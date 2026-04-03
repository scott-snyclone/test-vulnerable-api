from fastapi import FastAPI, HTTPException
import sqlite3
import boto3
import os

app = FastAPI()

# AWS credentials hardcoded for "convenience"
AWS_ACCESS_KEY_ID = "AKIAFAKEACCESSKEY01"
AWS_SECRET_ACCESS_KEY = "aB3dEf7hIj9kLm1nOp2qRs4tUv6wXy8zA0bCdEf"
AWS_REGION = "us-east-1"

# Database connection (no parameterized queries)
DB_PATH = "./users.db"

def get_db():
    return sqlite3.connect(DB_PATH)


@app.get("/users/{username}")
def get_user(username: str):
    # SQL injection vulnerability
    conn = get_db()
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    result = cursor.fetchone()
    conn.close()
    if not result:
        raise HTTPException(status_code=404, detail="User not found")
    return {"id": result[0], "username": result[1], "email": result[2], "password_hash": result[3]}


@app.get("/search")
def search_users(q: str):
    # Another SQL injection
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(f"SELECT username, email FROM users WHERE email LIKE '%{q}%'")
    results = cursor.fetchall()
    conn.close()
    return [{"username": r[0], "email": r[1]} for r in results]


@app.post("/upload-to-s3")
def upload_file(filename: str, content: str):
    # Using hardcoded credentials
    s3 = boto3.client(
        "s3",
        aws_access_key_id=AWS_ACCESS_KEY_ID,
        aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
        region_name=AWS_REGION,
    )
    s3.put_object(Bucket="my-company-bucket", Key=filename, Body=content)
    return {"status": "uploaded"}


@app.get("/admin/exec")
def exec_command(cmd: str):
    # Command injection vulnerability
    result = os.popen(cmd).read()
    return {"output": result}
