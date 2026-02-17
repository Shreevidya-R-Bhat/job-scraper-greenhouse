import json
import os
import re
import tldextract
from urllib.parse import urljoin


def get_domain(url):
    ext = tldextract.extract(url)
    return f"{ext.domain}.{ext.suffix}"


def clean_text(text):
    if not text:
        return None
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def save_json(domain, data):
    os.makedirs("output", exist_ok=True)
    path = f"output/{domain}_jobs.json"
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    return path


def load_rules():
    os.makedirs("rules", exist_ok=True)
    path = "rules/rules.json"

    if not os.path.exists(path):
        with open(path, "w") as f:
            json.dump({}, f)
        return {}

    with open(path, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            with open(path, "w") as fw:
                json.dump({}, fw)
            return {}



def save_rules(rules):
    with open("rules/rules.json", "w") as f:
        json.dump(rules, f, indent=2)


def absolute_url(base, link):
    if not link:
        return None
    return urljoin(base, link)
