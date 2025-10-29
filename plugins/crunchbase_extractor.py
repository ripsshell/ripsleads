import requests

def crunchbase_enrich(lead, config):
    api_key = config.get("crunchbase_api_key")
    if api_key:
        # Example: Use Crunchbase API for company enrichment (pseudo-code)
        # resp = requests.get("https://api.crunchbase.com/v3.1/organizations/" + lead["company_domain"], headers={"Authorization": "Bearer " + api_key})
        # if resp.status_code == 200:
        #     lead["crunchbase_enrichment"] = resp.json()
        # else:
        #     lead["crunchbase_enrichment"] = {"error": "API call failed"}
        lead["crunchbase_enrichment"] = {"status": "stub"}
    return lead
