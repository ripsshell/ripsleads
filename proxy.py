import requests
import random

def get_proxy(config):
    proxies = config.get("proxies", [])
    if proxies:
        return random.choice(proxies)
    return None

def get_session(config):
    proxy = get_proxy(config)
    session = requests.Session()
    if proxy:
        session.proxies = {"http": proxy, "https": proxy}
    session.headers.update({'User-Agent': config.get('user_agent', 'RipsLeadsBot/Enterprise')})
    return session
