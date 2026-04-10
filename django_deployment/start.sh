python managr.py migrate
python manage.py collectstatic --noinput
gunicorn django_deployment.wsgi:application