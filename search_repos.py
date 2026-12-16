import urllib.request
import urllib.parse
import json

# Search for more payroll/tax compliance open source repos
search_queries = [
    "payroll+tax+compliance+language:python+stars:>10",
    "payroll+language:python+stars:>50",
    "tax+calculation+language:python+stars:>50",
    "payroll+language:javascript+stars:>50",
    "payroll+language:go+stars:>50",
]

for query in search_queries:
    try:
        url = f'https://api.github.com/search/repositories?q={query}&sort=stars&order=desc&per_page=10'
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        r = urllib.request.urlopen(req)
        d = json.load(r)
        print(f"\nQuery: {query}")
        print(f"Total results: {d['total_count']}")
        for item in d['items'][:5]:
            print(f"  {item['full_name']}: {item['stargazers_count']} stars - {item['description'][:80] if item['description'] else 'No description'}")
    except Exception as e:
        print(f"Query failed: {query} - {e}")