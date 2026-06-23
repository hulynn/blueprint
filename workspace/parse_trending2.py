import re

with open('/sandbox/.hermes/trending_ts.html', 'r', encoding='utf-8') as f:
    content = f.read()

articles = re.findall(r'<article class="Box-row">(.*?)</article>', content, re.DOTALL)

results = []
for article in articles[:10]:
    name_match = re.search(r'<h2[^>]*>.*?<a[^>]*href="(/[^"]+)"[^>]*>', article, re.DOTALL)
    repo_name = ""
    if name_match:
        repo_name = name_match.group(1).strip('/')
    
    desc_match = re.search(r'<p class="col-9[^"]*"[^>]*>(.*?)</p>', article, re.DOTALL)
    description = ""
    if desc_match:
        description = desc_match.group(1).strip()
        description = re.sub(r'<[^>]+>', '', description).strip()
    
    stars_today_match = re.search(r'(\d[\d,]*)\s*stars\s*today', article)
    stars_today = ""
    if stars_today_match:
        stars_today = stars_today_match.group(1)
    
    # Try multiple patterns for total stars
    total_stars = ""
    # Pattern: SVG star icon followed by number in a link to stargazers
    ts_match = re.search(r'stargazers[^>]*>[\s\S]*?</svg>\s*([\d,]+)', article)
    if not ts_match:
        ts_match = re.search(r'<svg[^>]*class="octicon octicon-star"[\s\S]*?</svg>\s*([\d,]+)', article)
    if not ts_match:
        # Look for number right before "stars today" section but in a different context
        ts_match = re.search(r'/stargazers"[^>]*>[\s\S]*?([\d,]+)\s*<', article)
    if ts_match:
        total_stars = ts_match.group(1).strip()

    if repo_name:
        results.append({
            'name': repo_name,
            'description': description,
            'stars_today': stars_today,
            'total_stars': total_stars
        })

print(f"Found {len(results)} trending TypeScript repositories:\n")
for i, repo in enumerate(results, 1):
    total = f" (Total: {repo['total_stars']})" if repo['total_stars'] else ""
    print(f"{i}. {repo['name']}")
    print(f"   Description: {repo['description']}")
    print(f"   Stars today: +{repo['stars_today']}{total}")
    print()
