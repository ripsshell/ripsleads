# RipsLeads — Advanced Email Lead Scraper

## Features

- Distributed, scalable backend architecture
- Powerful email extraction (plain, mailto, obfuscated)
- JS rendering for dynamic sites
- Advanced validation (RFC, MX, SMTP, DNS)
- Company/person enrichment API ready
- Proxy pool management
- SQL/Postgres DB storage
- Audit logging & compliance
- Interactive CLI interface
- Plugin system for custom extractors/enrichments
- Replay/reprocess pipeline
- Export to CSV/JSON

## Quick Start

```bash
pip install -r requirements.txt
playwright install
python scripts/schedule_jobs.py
python main_worker.py
python scripts/replay_parser.py
```

## CLI Usage

See the CLI below for interactive commands.

## Extending

- Add your own extractor/enrichment in `plugins/`
- Write tests in `tests/`
- Configure proxies, APIs, DB, and more via `config.yaml`

## Compliance

- Respects robots.txt, rate limits, audit logging
- Opt-out/takedown workflow supported
