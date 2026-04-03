FROM python:3.11-slim

WORKDIR /app

# Secrets baked into image layers
ENV DATABASE_URL=postgresql://admin:SuperSecret123!@db:5432/appdb
ENV JWT_SECRET=my-super-secret-jwt-key-do-not-share
ENV AWS_ACCESS_KEY_ID=AKIAFAKEACCESSKEY01
ENV aws_secret_access_key=aB3dEf7hIj9kLm1nOp2qRs4tUv6wXy8zA0bCdEf

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
