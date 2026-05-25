FROM python:3.11

RUN apt-get update && apt-get install -y \
    swi-prolog \
    clisp

WORKDIR /app

COPY . .

RUN pip install -r requirements.txt

EXPOSE 5000

CMD ["python", "app.py"]