import re
from bs4 import BeautifulSoup
import socket
from datetime import datetime
import smtplib

EMAIL_RE = re.compile(r"[\w\.-]+@[\w\.-]+\.\w+")
OBFUSCATED_RE = re.compile(r"([a-zA-Z0-9_.+-]+)\s*\[\s*at\s*\]\s*([a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+)")
ROLE_EMAILS = {"no-reply", "support", "info", "admin", "contact", "sales", "help"}

def rfc_valid(email):
    return bool(re.match(EMAIL_RE, email))

def mx_valid(email):
    domain = email.split('@')[1]
    try:
        import dns.resolver
        answers = dns.resolver.resolve(domain, 'MX')
        return len(answers) > 0
    except Exception:
        return False

def smtp_probe(email):
    domain = email.split('@')[1]
    try:
        import dns.resolver
        mx_records = dns.resolver.resolve(domain, 'MX')
        mx_host = str(mx_records[0].exchange)
        server = smtplib.SMTP(timeout=10)
        server.connect(mx_host)
        server.helo()
        code, msg = server.rcpt(email)
        server.quit()
        return code == 250
    except Exception:
        return False

def is_role_email(email):
    prefix = email.split("@")[0].lower()
    return any(role in prefix for role in ROLE_EMAILS)

def normalize(email):
    return email.strip().lower()

def parse_and_extract(html, source_url, headers):
    soup = BeautifulSoup(html, "lxml")
    text = soup.get_text(" ", strip=True)
    found = set()
    # Plain emails
    for email in re.findall(EMAIL_RE, text):
        if rfc_valid(email):
            found.add(normalize(email))
    # Mailto links
    for link in soup.find_all("a", href=True):
        if link['href'].startswith("mailto:"):
            email = normalize(link['href'][7:])
            if rfc_valid(email):
                found.add(email)
    # Obfuscated
    for match in OBFUSCATED_RE.findall(text):
        email = normalize(f"{match[0]}@{match[1]}")
        if rfc_valid(email):
            found.add(email)

    leads = []
    for email in found:
        if is_role_email(email):
            continue
        lead = {
            "email": email,
            "normalized_email": email,
            "source_url": source_url,
            "snippet": text[max(0, text.find(email)-30):text.find(email)+60],
            "page_title": soup.title.string if soup.title else "",
            "discovered_at": datetime.utcnow().isoformat(),
            "deliverability_score": int(rfc_valid(email)) + int(mx_valid(email)),
            "smtp_deliverable": smtp_probe(email) if headers.get("smtp_probe", False) else None,
            "extraction_method": "regex",
            "raw_html_reference": None,
            "legal_flag": "",
            "workspace_id": "",
        }
        leads.append(lead)

    links = set()
    for tag in soup.find_all("a", href=True):
        href = tag['href']
        if href.startswith("/"):
            href = source_url.rstrip("/") + href
        if href.startswith("http"):
            links.add(href)
    return leads, links
