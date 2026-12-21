from common import *

TRAINING = {
    "installation": ["install new equipment", "new system setup installation", "fit replacement unit", "install fixtures"],
    "repair": ["fix broken system", "repair leaking equipment", "fault troubleshooting", "service breakdown"],
    "maintenance": ["routine maintenance inspection", "annual service check", "preventive servicing", "scheduled tune up"]
}
RATES = {"Installation": 180, "Repair": 120, "Maintenance": 85}

def run(d):
    customer = required(d, "customer")
    scope = required(d, "scope")
    service = choice(d, "service", list(RATES))
    hours = number(d, "hours", 1, 100)
    materials = number(d, "materials", 0, 100000)
    model = classify(scope, TRAINING)
    labor = hours * RATES[service]
    subtotal = labor + materials
    mismatch = model["label"] not in (service.lower(), "unknown")
    return result("Draft estimate", ("Scope may not match the selected service; review before approval. " if mismatch else "") + "Price uses the fixed demo rate card; no invented model prices.",
        [["Labor", f"${labor:,}"], ["Materials", f"${materials:,}"], ["Estimate total", f"${subtotal:,}"]],
        [["Customer", customer], ["Scope", scope], ["Service", service], ["Labor", f"{hours} h × ${RATES[service]}/h"], ["Materials", f"${materials:,}"], ["Total (excl. tax)", f"${subtotal:,}"]],
        ["Analyze scope", "Apply rate card", "Human approval"], "Draft", ["Approve estimate"], model, total=subtotal)

def transition(r, action):
    if action != "Approve estimate":
        raise ValueError("Unknown action")
    r["status"] = "Approved"
    r["title"] = "Approved estimate"
    r["summary"] = "Estimate approved in the demo. Download the PDF for review; no email was sent."
    r["actions"] = []
    return r
