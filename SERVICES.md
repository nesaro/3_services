# services specs

**Stack**
* Django REST Framework and PostgreSQL
* Celery with Redis for background tasks

**Requirements**
* Finish something
* resilient
* test suite important stuff
* runnable with 1 command
* share thinking
* share AI usage
* example requests

## track 1

Chat service that answers questions from public data. Users post async data, reply by a worker that calls llm with rag. Focus on slow calls, fail, retries and order.

example data:
* en.wikipedia.org/api/rest_v1/page/summary
* openlibrary.org/search.json

## track 2

dump data into postgres with a regular task, then provide filterable, paginated api. manage reruns, incomplete ingestion, bad data. Make query performant

example data:
* api.gleif.org/api/v1/lei-records
* earthquake.usgs.gov/fdsnws/event/1/
* eonet.gsfc.nasa.gov/api/v3/events

## track 3

Make a management system that produce deadlines and reminders. deadlines on weekend or bank holiday will go to the next working day. No duplicates, safe to retry.

bank holidays source: www.gov.uk/bank-holidays.json



