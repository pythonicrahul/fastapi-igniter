from celery import Celery

celery_app = Celery("worker")
celery_app.config_from_object("celery-app.celeryconfig")
celery_app.autodiscover_tasks(["celery-app"])
