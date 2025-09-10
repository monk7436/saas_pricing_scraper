import requests
from dotenv import load_dotenv
import os
import random
import time
import pandas as pd
from parsers import parse_zapier, parse_hubspot, parse_monday, parse_n8n

load_dotenv()

USER_AGENTS = os.getenv("USER_AGENT_LIST").split(",")
DELAY = float(os.getenv("REQUEST_DELAY", 2))
OUTPUT_FILE = os.getenv("OUTPUT_FILE", "out/normalized.csv")

SITES = {
    "https://zapier.com/pricing": parse_zapier,
    "https://www.hubspot.com/pricing": parse_hubspot,
    "https://monday.com/pricing": parse_monday,
    "https://n8n.io/pricing": parse_n8n
}

def fetch_page(url):
    headers = {
        "User-Agent": random.choice(USER_AGENTS)
    }
    print(f"Fetching {url}")
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            return response.text
        else:
            print(f"Failed to fetch {url}, status: {response.status_code}")
            return None
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return None

def save_raw(html, url):
    filename = url.replace("https://", "").replace("/", "_") + ".html"
    path = os.path.join("raw", filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)

def main():
    os.makedirs("raw", exist_ok=True)
    os.makedirs("out", exist_ok=True)
    results = []

    for url, parser in SITES.items():
        html = fetch_page(url)
        if html:
            save_raw(html, url)
            data = parser(html, url)
            results.append(data)
            time.sleep(DELAY)

    df = pd.DataFrame(results)
    df.to_csv(OUTPUT_FILE, index=False)
    print(f"Saved {len(results)} entries to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
