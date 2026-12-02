POSTGRES_DB_LABEL = 'postgres-deadline'
runserver:
	uv run manage.py runserver

addpackages:
	uv add django
	uv add celery
	uv add djangorestframework
	uv add psycopg
startdb:
	#https://hub.docker.com/_/postgres/
	docker run --name $(POSTGRES_DB_LABEL) -e POSTGRES_PASSWORD=mysecretpassword -p 5432:5432 -d postgres
stopdb:
	docker stop $(POSTGRES_DB_LABEL)

# ran from parent directory
initproject:
	uv init --no-package deadline_reminder

initdjango:
	uv run django-admin startproject deadline_reminder .

createapp:
	uv run manage.py startapp management_system

makemigrations:
	uv run manage.py makemigrations management_system
migrate:
	uv run manage.py migrate
