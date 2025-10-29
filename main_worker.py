import logging
import time
import yaml
from db_model import DBSession, Lead, RawHTML, init_db
from queue_manager import get_next_job, mark_job_done
from extractor import parse_and_extract
from enrichment import enrich_lead
from proxy import get_session
from utils.logging_utils import audit_log
from metrics import start_metrics_server, record_scrape

def process_job(job, config):
    session = get_session(config)
    url = job["url"]
    start = time.time()
    try:
        resp = session.get(url, timeout=15)
        html = resp.text
        leads, links = parse_and_extract(html, url, resp.headers)
        for lead in leads:
            lead = enrich_lead(lead, config)
            db_lead = Lead.from_dict(lead)
            DBSession.add(db_lead)
        DBSession.add(RawHTML(url=url, html=html, timestamp=time.time()))
        DBSession.commit()
        mark_job_done(job["id"])
        audit_log(config["audit_log_path"], f"Processed {url}, found {len(leads)} leads")
        logging.info(f"Processed {url}, found {len(leads)} leads")
        # Prometheus metrics
        record_scrape(len(leads), time.time() - start)
    except Exception as e:
        logging.error(f"Error processing {url}: {e}")
        audit_log(config["audit_log_path"], f"Error processing {url}: {e}")

def worker_loop(config):
    while True:
        job = get_next_job(config)
        if job:
            process_job(job, config)
        else:
            time.sleep(config.get("idle_sleep", 5))

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    with open("config.yaml") as f:
        config = yaml.safe_load(f)
    init_db(config["db_url"])
    start_metrics_server()  # Start Prometheus metrics HTTP server
    worker_loop(config)
