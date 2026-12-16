import urllib.request
import json

repos = [
    "horilla/horilla-hr",
    "VonHoltenCodes/SlowBooks-Pro-2026",
    "yarsa/nepal-compliance",
    "frappe/india-payroll",
    "OCA/payroll",
    "PSLmodels/Tax-Calculator",
    "karanb192/itr-wala",
    "PolicyEngine/policyengine-us",
    "OCA/hr-payroll",
]

for repo in repos:
    try:
        req = urllib.request.Request(f'https://api.github.com/repos/{repo}', headers={'User-Agent': 'Mozilla/5.0'})
        r = urllib.request.urlopen(req)
        d = json.load(r)
        print(f"{repo}: {d['stargazers_count']} stars")
    except Exception as e:
        print(f"{repo}: Error - {e}")