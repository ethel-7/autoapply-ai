
import os
import time
from redis import Redis
from rq import Worker, Queue, Connection

redis_url = os.environ.get("REDIS_URL", "redis://redis:6379/0")
listen = ["default"]

def run_worker():
    redis_conn = Redis.from_url(redis_url)
    with Connection(redis_conn):
        worker = Worker(map(Queue, listen))
        print("[worker] Starting RQ worker...")
        worker.work(with_scheduler=True)

if __name__ == '__main__':
    run_worker()
