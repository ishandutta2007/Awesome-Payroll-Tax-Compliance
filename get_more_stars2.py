import urllib.request
import json

# Get some more stars for relevant repos
repos = [
    "OCA/hr-payroll",
    "SymmetrySoftware/payroll-tax-engine",
    "checkhq/check",
    "gusto/gusto-embed",
    "avalara/avalara-sdk",
    "sovos/sovos-sdk",
    "greenshades/greenshades-api",
]

for repo in repos:
    try:
        req = urllib.request.Request(f'https://api.github.com/repos/{repo}', headers={'User-Agent': 'Mozilla/5.0'})
        r = urllib.request.urlopen(req)
        d = json.load(r)
        print(f"{repo}: {d['stargazers_count']} stars")
    except Exception as e:
        print(f"{repo}: Error - {e}")