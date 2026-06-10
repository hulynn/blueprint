import re

with open('/sandbox/.hermes/trending.html', 'r') as f:
    html = f.read()

# Find all article/repo blocks
articles = re.findall(r'<article class="Box-row">(.*?)</article>', html, re.DOTALL)

repos = []
for article in articles[:7]:
    # Get repo name from the h2 > a link which has the pattern /owner/repo
    h2_match = re.search(r'<h2[^>]*>.*?<a[^>]*href="/([^"?]+)"[^>]*>.*?</a>.*?</h2>', article, re.DOTALL)
    if not h2_match:
        # Try another pattern - look for the span with repo name
        spans = re.findall(r'<span class="text-normal">\s*([^<]+)\s*</span>\s*/\s*<a[^>]*>([^<]+)</a>', article, re.DOTALL)
        if spans:
            repo_name = f"{spans[0][0].strip()}/{spans[0][1].strip()}"
        else:
            # Try to find from inline link pattern
            repo_links = re.findall(r'href="/([a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+)"', article)
            repo_name = repo_links[0] if repo_links else "N/A"
    else:
        repo_name = h2_match.group(1).strip()
    
    # Get description
    desc_match = re.search(r'<p class="col-9 color-fg-muted my-1 pr-4">\s*(.*?)\s*</p>', article, re.DOTALL)
    description = desc_match.group(1).strip() if desc_match else "No description"
    description = re.sub(r'<[^>]+>', '', description)
    description = description.replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>').replace('&#39;', "'").replace('&quot;', '"')
    description = ' '.join(description.split())
    
    # Get total stars - look for the /stargazers link
    stars_match = re.search(r'/stargazers[^>]*>.*?</svg>\s*([\d,]+)\s*</a>', article, re.DOTALL)
    if not stars_match:
        # Try another pattern
        stars_match = re.search(r'(?:octicon-star|svg).*?([\d,]+)\s*</a>', article, re.DOTALL)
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

print("GitHub Trending Python Repositories (Today)")
print("=" * 80)
for i, r in enumerate(repos, 1):
    print(f"\n{i}. {r['name']}")
    print(f"   Description: {r['description'][:200]}")
    print(f"   Total Stars: {r['total_stars']} | Stars Today: {r['stars_today']}")
    print("-" * 80)
