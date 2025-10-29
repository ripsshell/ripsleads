from prometheus_client import Counter, Histogram, start_http_server

scrape_counter = Counter('ripsleads_scrape_total', 'Total number of scrapes')
lead_counter = Counter('ripsleads_leads_total', 'Total number of leads found')
scrape_duration = Histogram('ripsleads_scrape_duration_seconds', 'Scrape duration in seconds')

def start_metrics_server(port=8000):
    start_http_server(port)

def record_scrape(leads_count, duration):
    scrape_counter.inc()
    lead_counter.inc(leads_count)
    scrape_duration.observe(duration)
