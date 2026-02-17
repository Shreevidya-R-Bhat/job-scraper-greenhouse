from scraper import scrape_site
import sys
import json
from urllib.parse import urlparse

def main():
    url = sys.argv[1]
    domain = urlparse(url).netloc.replace("www.", "")

    jobs = scrape_site([{"url": url}])

    # ✅ VERY IMPORTANT
    if jobs is None:
        jobs = []

    output = {
        "company_domain": domain,
        "total_jobs": len(jobs),
        "jobs": jobs
    }

    with open(f"output/{domain}_jobs.json", "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2)

    print(f"[✓] Saved results to output/{domain}_jobs.json")

if __name__ == "__main__":
    main()
