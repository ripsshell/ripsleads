import yaml
from queue_manager import schedule_jobs

if __name__ == "__main__":
    with open("config.yaml") as f:
        config = yaml.safe_load(f)
    urls = config.get("start_urls", [])
    schedule_jobs(urls, config)
