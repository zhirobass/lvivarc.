@echo off
cd /d "%~dp0"
if not exist .venv py -m venv .venv
.venv\Scripts\python -m pip install "Django>=5.2,<6" Pillow
.venv\Scripts\python manage.py migrate
.venv\Scripts\python manage.py runserver
pause