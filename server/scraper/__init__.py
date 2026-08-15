from celery import Celery

app = Celery("scrape", broker="librabbitmq://guest:guest@localhost:5672")
