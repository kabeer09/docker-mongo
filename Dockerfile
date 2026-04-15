FROM python

WORKDIR /app

RUN mkdir -p app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . /app

EXPOSE 5000

CMD ["python", "app/app.py"]