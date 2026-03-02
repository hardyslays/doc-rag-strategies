import time
import os
import sys

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

def start_worker():
    """
    Start the async task worker.
    This could be `celery -A backend.main worker` 
    or a custom async polling loop grabbing jobs from RabbitMQ/Redis.
    """
    print("Starting backend worker...")
    print("Listening for jobs on RabbitMQ/Redis queue...")
    
    try:
        while True:
            # Poll for tasks
            time.sleep(1)
    except KeyboardInterrupt:
        print("Worker stopped.")

if __name__ == "__main__":
    start_worker()
