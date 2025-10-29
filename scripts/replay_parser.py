import os
import yaml
from db_model import DBSession, RawHTML
from extractor import parse_and_extract
from enrichment import enrich_lead
from storage import LeadStorage

def replay_all(config):
    storage = LeadStorage()
    for html_obj in DBSession.query(RawHTML).all():
        leads, _ = parse_and_extract(html_obj.html, html_obj.url, {})
        for lead in leads:
            lead = enrich_lead(lead, config)
            storage.add_lead(lead)
    storage.export_csv(config.get("output_csv", "data/leads/leads.csv"))

if __name__ == "__main__":
    with open("config.yaml") as f:
        config = yaml.safe_load(f)
    replay_all(config)
