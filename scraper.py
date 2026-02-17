from botasaurus.browser import browser

@browser()
def scrape_site(driver, data):
    url = data["url"]
    driver.get(url)
    driver.sleep(5)

    jobs = []

    # Greenhouse job links
    job_elements = driver.select_all("a[href*='/jobs/']")

    for job in job_elements:
        title = job.text.strip()
        link = job.get_attribute("href")

        if title and link:
            jobs.append({
                "title": title,
                "link": link
            })

    return jobs
