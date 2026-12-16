import urllib.request
import json

repos = [
    "devag7/jantahr",
    "frappe/hrms",
    "openbooks/openbooks",
]

for repo in repos:
    try:
        req = urllib.request.Request(f'https://api.github.com/repos/{repo}', headers={'User-Agent': 'Mozilla/5.0'})
        r = urllib.request.urlopen(req)
        d = json.load(r)
        print(f"{repo}: {d['stargazers_count']} stars")
    except Exception as e:
        print(f"{repo}: Error - {e}")