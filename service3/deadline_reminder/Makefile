POSTGRES_DB_LABEL = 'postgres-deadline'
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
init:
	uv init --no-package deadline_reminder

