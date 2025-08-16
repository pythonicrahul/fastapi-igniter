from .celery_worker import celery_app

@celery_app.task
def print_hello():
    print("✅ Hello from periodic task!")
