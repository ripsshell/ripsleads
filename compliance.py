from db_model import DBSession, Lead
import yaml

def is_opted_out(email):
    with open("audit/audit.log") as f:
        return any(email in line for line in f if "OPT-OUT" in line)

def optout(email):
    with open("audit/audit.log", "a") as f:
        f.write(f"OPT-OUT {email}\n")

def takedown(email):
    # Remove from database
    DBSession.query(Lead).filter(Lead.email == email).delete()
    DBSession.commit()
    with open("audit/audit.log", "a") as f:
        f.write(f"TAKEDOWN {email}\n")

def enforce_gdpr_ccpa():
    # Example: Auto-purge old leads
    import datetime
    cutoff = datetime.datetime.utcnow() - datetime.timedelta(days=365)
    DBSession.query(Lead).filter(Lead.discovered_at < cutoff).delete()
    DBSession.commit()
