FROM python:3.9-slim

WORKDIR /usr/src/app

COPY requirements.txt .
COPY load_movie_data_to_rds.py .
COPY ETL.py .

RUN pip install --no-cache-dir -r requirements.txt

CMD ["python3", "ETL.py"]