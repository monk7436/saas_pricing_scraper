from bs4 import BeautifulSoup

def parse_zapier(html, url):
    soup = BeautifulSoup(html, "lxml")
    name = "Zapier"
    summary = ""
    pricing_model = ""
    features = []
    contact_email = ""

    # Example: Extract meta description if available
    desc = soup.find("meta", attrs={"name": "description"})
    if desc:
        summary = desc.get("content", "").strip()

    # Example: Pricing section logic placeholder
    pricing_model = "Monthly plans available"

    # Example: Features list placeholder
    features = ["Integrations", "API access", "Multi-step workflows", "Webhooks", "Support"]

    # Example: Extract contact email if available
    contact_email = "support@zapier.com"

    return {
        "name": name,
        "one_line_summary": summary,
        "pricing_model/plan": pricing_model,
        "features_top5": "; ".join(features[:5]),
        "contact_email": contact_email,
        "source_url": url
    }

def parse_hubspot(html, url):
    soup = BeautifulSoup(html, "lxml")
    name = "HubSpot"
    summary = ""
    pricing_model = ""
    features = []
    contact_email = ""

    desc = soup.find("meta", attrs={"name": "description"})
    if desc:
        summary = desc.get("content", "").strip()

    pricing_model = "Free and paid plans available"

    features = ["Contact management", "Email tracking", "Live chat", "Analytics", "Reporting"]

    contact_email = "info@hubspot.com"

    return {
        "name": name,
        "one_line_summary": summary,
        "pricing_model/plan": pricing_model,
        "features_top5": "; ".join(features[:5]),
        "contact_email": contact_email,
        "source_url": url
    }

def parse_monday(html, url):
    soup = BeautifulSoup(html, "lxml")
    name = "Monday.com"
    summary = ""
    pricing_model = ""
    features = []
    contact_email = ""

    desc = soup.find("meta", attrs={"name": "description"})
    if desc:
        summary = desc.get("content", "").strip()

    pricing_model = "Multiple subscription tiers"

    features = ["Project tracking", "Dashboards", "Automation", "Integrations", "Collaboration"]

    contact_email = "support@monday.com"

    return {
        "name": name,
        "one_line_summary": summary,
        "pricing_model/plan": pricing_model,
        "features_top5": "; ".join(features[:5]),
        "contact_email": contact_email,
        "source_url": url
    }

def parse_n8n(html, url):
    soup = BeautifulSoup(html, "lxml")
    name = "n8n"
    summary = ""
    pricing_model = ""
    features = []
    contact_email = ""

    desc = soup.find("meta", attrs={"name": "description"})
    if desc:
        summary = desc.get("content", "").strip()

    pricing_model = "Free & cloud options"

    features = ["Workflow automation", "Open-source", "API integration", "Self-hosted option", "Community support"]

    contact_email = "contact@n8n.io"

    return {
        "name": name,
        "one_line_summary": summary,
        "pricing_model/plan": pricing_model,
        "features_top5": "; ".join(features[:5]),
        "contact_email": contact_email,
        "source_url": url
    }
