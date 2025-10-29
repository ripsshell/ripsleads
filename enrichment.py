import requests

def enrich_lead(lead, config):
    api_key = config.get("clearbit_api_key")
    if api_key:
        try:
            resp = requests.get(
                f"https://person.clearbit.com/v2/combined/find?email={lead['email']}",
                headers={"Authorization": f"Bearer {api_key}"}
            )
            if resp.status_code == 200:
                data = resp.json()
                lead["enrichment"] = {
                    "company": data.get("company", {}),
                    "person": data.get("person", {}),
                    "confidence": data.get("confidence", 0)
                }
        except Exception as e:
            lead["enrichment"] = {"error": str(e)}
    else:
        lead["enrichment"] = {}
    return lead
