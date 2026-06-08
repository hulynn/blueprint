import re

with open('/sandbox/.hermes/trending_rust.html', 'r', encoding='utf-8') as f:
    html = f.read()

articles = re.split(r'<article class="Box-row">', html)[1:]

results = []
for i, article in enumerate(articles[:10]):
    # The h2 contains a link like /owner/repo - find all hrefs and pick the one 
    # that matches owner/repo pattern (not /sponsors/, /stargazers, etc.)
    all_hrefs = re.findall(r'href="(/[^"]+)"', article)
    repo_path = None
    for h in all_hrefs:
        h_clean = h.strip('/')
        parts = h_clean.split('/')
        if len(parts) == 2 and parts[0] not in ('sponsors', 'topics', 'collections'):
            repo_path = '/' + h_clean
            break
    
    if not repo_path:
        # fallback: extract from the h2 link text which typically has owner / repo
        name_match = re.search(r'<h2[^>]*>(.*?)</h2>', article, re.DOTALL)
        if name_match:
            text = re.sub(r'<[^>]+>', '', name_match.group(1))
            text = text.strip().replace('\n', '').replace(' ', '')
            repo_path = '/' + text.replace('/', '/', 1)
    
    if not repo_path:
        repo_path = "/unknown"
    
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
