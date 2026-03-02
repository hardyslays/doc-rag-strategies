# Core queue client (RabbitMQ or Redis, RQ/Celery wrapper)

def enqueue_task(task_name: str, *args, **kwargs):
    # This is a proxy method to add jobs to the queue
    print(f"Enqueuing task: {task_name}")
    pass
