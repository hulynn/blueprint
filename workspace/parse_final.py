import re

with open('/sandbox/.hermes/trending.html', 'r') as f:
    html = f.read()

articles = re.findall(r'<article class="Box-row">(.*?)</article>', html, re.DOTALL)

repos = []
for article in articles[:7]:
    # Get repo name from h2 > a link
    h2_match = re.search(r'<h2 class="h3 lh-condensed">.*?<a[^>]*href="/([^"]+)"[^>]*>.*?</a>\s*</h2>', article, re.DOTALL)
    if h2_match:
        repo_name = h2_match.group(1).strip()
    else:
        # Fallback: extract from span pattern
        name_match = re.search(r'<span[^>]*class="text-normal">\s*(\S+)\s*/\s*</span>\s*(\S+)</a>', article, re.DOTALL)
        if name_match:
            repo_name = f"{name_match.group(1)}/{name_match.group(2)}"
        else:
            repo_name = "N/A"
    
    # Get description - class contains tmp-pr-4
    desc_match = re.search(r'<p class="col-9 color-fg-muted my-1 tmp-pr-4">\s*(.*?)\s*</p>', article, re.DOTALL)
    if not desc_match:
        desc_match = re.search(r'<p class="col-9 color-fg-muted my-1[^"]*">\s*(.*?)\s*</p>', article, re.DOTALL)
    description = desc_match.group(1).strip() if desc_match else "No description"
    description = re.sub(r'<[^>]+>', '', description)
    description = description.replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>').replace('&#39;', "'").replace('&quot;', '"')
    description = ' '.join(description.split())
    
    # Get total stars from /stargazers link
    stars_match = re.search(r'/stargazers[^>]*>.*?([\d,]+)\s*</a>', article, re.DOTALL)
    total_stars = stars_match.group(1).strip() if stars_match else "N/A"
    
    # Get stars today
    today_match = re.search(r'([\d,]+)\s*stars today', article)
    stars_today = today_match.group(1).strip() if today_match else "N/A"
    
    repos.append({
        'name': repo_name,
        'description': description,
        'total_stars': total_stars,
        'stars_today': stars_today
    })

print("GitHub Trending Python Repositories (Today) - June 10, 2026")
print("=" * 80)
for i, r in enumerate(repos, 1):
    print(f"\n{i}. {r['name']}")
    print(f"   Description: {r['description']}")
    print(f"   ⭐ Total Stars: {r['total_stars']} | 🔥 Stars Today: {r['stars_today']}")
    print("-" * 80)
