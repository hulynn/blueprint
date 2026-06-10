import re

with open('/sandbox/.hermes/trending.html', 'r') as f:
    html = f.read()

# Find all article/repo blocks
# Repos are in <article> tags
articles = re.findall(r'<article class="Box-row">(.*?)</article>', html, re.DOTALL)

repos = []
for article in articles[:7]:
    # Get repo name (owner/name)
    name_match = re.search(r'href="/([^"]+)"', article)
    repo_name = name_match.group(1).strip() if name_match else "N/A"
    
    # Get description
    desc_match = re.search(r'<p class="col-9 color-fg-muted my-1 pr-4">\s*(.*?)\s*</p>', article, re.DOTALL)
    description = desc_match.group(1).strip() if desc_match else "No description"
    # Clean HTML entities
    description = description.replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>').replace('&#39;', "'").replace('&quot;', '"')
    
    # Get total stars
    stars_match = re.search(r'class="Link--muted d-inline-block mr-3"[^>]*>\s*.*?</svg>\s*([\d,]+)\s*</a>', article, re.DOTALL)
    if not stars_match:
        stars_match = re.search(r'stargazers[^>]*>.*?</svg>\s*([\d,]+)\s*</a>', article, re.DOTALL)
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

print(f"GitHub Trending Python Repositories (Today) - Found {len(articles)} total\n")
print("=" * 80)
for i, r in enumerate(repos, 1):
    print(f"\n{i}. {r['name']}")
    print(f"   Description: {r['description']}")
    print(f"   Total Stars: {r['total_stars']} | Stars Today: {r['stars_today']}")
    print("-" * 80)
