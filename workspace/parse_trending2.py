import re

with open('/sandbox/.hermes/trending_rust.html', 'r', encoding='utf-8') as f:
    html = f.read()

articles = re.split(r'<article class="Box-row">', html)[1:]

results = []
for i, article in enumerate(articles[:10]):
    # Find the h2 with the repo link - pattern: /owner/repo
    href_match = re.search(r'<h2[^>]*>\s*<a\s+href="(/[^/]+/[^/"]+)"', article, re.DOTALL)
    if not href_match:
        # Broader: find first link that looks like /owner/repo (exactly 2 segments)
        all_hrefs = re.findall(r'href="(/[^"]+)"', article)
        for h in all_hrefs:
            parts = h.strip('/').split('/')
            if len(parts) == 2:
                href_match = h
                break
        if isinstance(href_match, str):
            repo_path = href_match
        else:
            repo_path = "/unknown"
    else:
        repo_path = href_match.group(1).strip()
    
    repo_url = f"https://github.com{repo_path}"
    repo_name = repo_path.lstrip('/')
    
    desc_match = re.search(r'<p class="col-9[^"]*"[^>]*>(.*?)</p>', article, re.DOTALL)
    description = ""
    if desc_match:
        description = re.sub(r'<[^>]+>', '', desc_match.group(1)).strip()
        description = description.replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>')
    
    stars_today_match = re.search(r'(\d[\d,]*)\s+stars?\s+today', article)
    stars_today = stars_today_match.group(1) if stars_today_match else "N/A"
    
    results.append({
        'rank': i + 1,
        'name': repo_name,
        'description': description,
        'stars_today': stars_today,
        'url': repo_url
    })

for r in results:
    print(f"#{r['rank']}: {r['name']}")
    print(f"   Description: {r['description']}")
    print(f"   Stars today: {r['stars_today']}")
    print(f"   URL: {r['url']}")
    print()
