import urllib.request
import json

# Search for more specific repos
search_queries = [
    "paye+language:dart+stars:>10",
    "jantahr+language:python",
    "payroll+india+language:python+stars:>10",
    "payroll+hr+language:python+stars:>100",
    "tax+engine+language:python+stars:>10",
    "payroll+software+open+source+stars:>100",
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