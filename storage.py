import csv
import json
from collections import OrderedDict

class LeadStorage:
    def __init__(self):
        self.leads = OrderedDict()

    def add_lead(self, lead):
        key = lead["normalized_email"] + "|" + lead["source_url"]
        if key not in self.leads:
            self.leads[key] = lead

    def export_csv(self, filename):
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=[
                "email", "normalized_email", "source_url", "snippet", "page_title",
                "discovered_at", "deliverability_score", "smtp_deliverable",
                "extraction_method", "enrichment", "raw_html_reference", "legal_flag", "workspace_id"
            ])
            writer.writeheader()
            for lead in self.leads.values():
                row = lead.copy()
                row["enrichment"] = str(row.get("enrichment", {}))
                writer.writerow(row)
        print(f"Exported {len(self.leads)} leads to {filename}")

    def export_json(self, filename):
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(list(self.leads.values()), f, indent=2)
        print(f"Exported {len(self.leads)} leads to {filename}")
