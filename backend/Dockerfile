FROM python:3.12

WORKDIR /app

COPY ./../requirements.txt /app/
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

COPY start-container.sh /app/
RUN chmod +x start-container.sh

COPY . /app/

EXPOSE 8000

CMD ["bash", "start-container.sh"]