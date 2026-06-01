#!/bin/bash

echo "Installing python packages (1/3)"
cat requirements.txt

echo "Installing python packages (1/3)"
pip install -r requirements.txt

echo "Migrate database (1/3)"
python manage.py makemigrations
python manage.py migrate

echo "Starting server (1/3)"
python manage.py runserver 0.0.0.0:8000