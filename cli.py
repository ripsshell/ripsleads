import click
import yaml
from queue_manager import schedule_jobs
from main_worker import worker_loop
from scripts.replay_parser import replay_all
from storage import LeadStorage
import os

@click.group()
def cli():
    """RipsLeads: Advanced Email Lead Scraper CLI"""

@cli.command()
@click.option('--config', default="config.yaml", help='Config file path.')
def crawl(config):
    """Start distributed crawler worker"""
    with open(config) as f:
        cfg = yaml.safe_load(f)
    worker_loop(cfg)

@cli.command()
@click.option('--config', default="config.yaml", help='Config file path.')
def schedule(config):
    """Schedule jobs from config start_urls"""
    with open(config) as f:
        cfg = yaml.safe_load(f)
    schedule_jobs(cfg['start_urls'], cfg)

@cli.command()
@click.option('--config', default="config.yaml", help='Config file path.')
def replay(config):
    """Replay/extract from stored raw HTML"""
    with open(config) as f:
        cfg = yaml.safe_load(f)
    replay_all(cfg)

@cli.command()
@click.option('--csv', default="data/leads/leads.csv", help='CSV file to export.')
@click.option('--json', default="data/leads/leads.json", help='JSON file to export.')
def export(csv, json):
    """Export leads from current session to CSV/JSON"""
    storage = LeadStorage()
    storage.export_csv(csv)
    storage.export_json(json)

@cli.command()
def test():
    """Run extractor unit tests"""
    os.system("python -m unittest tests/test_extractor.py")

if __name__ == "__main__":
    cli()
