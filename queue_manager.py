import redis
import uuid
import time
import yaml

def get_redis(config):
    return redis.Redis(host=config["redis_host"], port=config["redis_port"], db=0)

def enqueue_job(url, config):
    r = get_redis(config)
    job_id = str(uuid.uuid4())
    job = {"id": job_id, "url": url, "timestamp": time.time()}
    r.lpush("job_queue", str(job))
    return job_id

def get_next_job(config):
    r = get_redis(config)
    job = r.rpop("job_queue")
    if job:
        return eval(job)
    return None

def mark_job_done(job_id):
    # Could implement persistent audit here
    pass

def schedule_jobs(urls, config):
    for url in urls:
        enqueue_job(url, config)

if __name__ == "__main__":
    with open("config.yaml") as f:
        config = yaml.safe_load(f)
    urls = config.get("start_urls", [])
    schedule_jobs(urls, config)
