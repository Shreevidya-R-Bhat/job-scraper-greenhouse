from bs4 import BeautifulSoup
from utils import clean_text, absolute_url


def extract_jobs(html, base_url):
    soup = BeautifulSoup(html, "lxml")
    jobs = []
    seen = set()

    # Greenhouse / Lever / common boards
    job_links = soup.select("a[href*='/jobs/'], a[href*='/positions/']")

    for link in job_links:
        title = clean_text(link.get_text())
        href = link.get("href")

        if not title or not href:
            continue

        apply_link = absolute_url(base_url, href)
        key = f"{title}-{apply_link}"

        if key in seen:
            continue
        seen.add(key)

        jobs.append({
            "title": title,
            "location": None,
            "experience": None,
            "employment_type": None,
            "description": None,
            "apply_link": apply_link
        })

    return jobs
