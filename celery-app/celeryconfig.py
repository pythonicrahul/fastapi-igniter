import os 

REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))

broker_url = f"redis://{REDIS_HOST}:{REDIS_PORT}/0"
result_backend = f"redis://{REDIS_HOST}:{REDIS_PORT}/0"

# python -m uvicorn main:app --reload
# python -m celery -A app.celery_worker.celery_app worker --loglevel=info
# python -m celery -A app.celery_worker.celery_app worker --loglevel=info --concurrency=4
# python -m celery -A app.celery_worker.celery_app beat --loglevel=info


# Run every 2 minutes
beat_schedule = {
    "print-hello-every-2-minutes": {
        "task": "celery-app.tasks.print_hello",
        "schedule": 120.0,  # seconds (2 minutes)
    }
}

timezone = "UTC"
