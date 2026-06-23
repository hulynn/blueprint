import re

with open('/sandbox/.hermes/trending_raw.html', 'r') as f:
    html = f.read()

# Split by article tags (each repo is in an <article> tag)
articles = re.split(r'<article', html)[1:]  # skip first empty split

repos = []
for article in articles[:10]:
    # Extract repo name (owner/repo)
    name_match = re.search(r'<h2[^>]*>.*?<a[^>]*href="(/[^"]+)"', article, re.DOTALL)
    if name_match:
        repo_path = name_match.group(1).strip('/')
    else:
        continue
    
    # Extract description
    desc_match = re.search(r'<p class="col-9[^"]*"[^>]*>(.*?)</p>', article, re.DOTALL)
    if desc_match:
        description = re.sub(r'<[^>]+>', '', desc_match.group(1)).strip()
    else:
        description = "No description"
    
    # Extract stars today
    stars_today_match = re.search(r'(\d[\d,]*)\s*stars\s*today', article)
    if stars_today_match:
        stars_today = stars_today_match.group(1)
    else:
        stars_today = "N/A"
    
    # Extract total stars
    total_stars_match = re.findall(r'<a[^>]*class="[^"]*Link[^"]*"[^>]*href="[^"]*stargazers[^"]*"[^>]*>\s*([\d,]+)\s*</a>', article, re.DOTALL)
    if not total_stars_match:
        total_stars_match = re.findall(r'<svg[^>]*class="octicon octicon-star[^"]*"[^>]*/?>.*?</svg>\s*([\d,]+)', article, re.DOTALL)
    total_stars = total_stars_match[0] if total_stars_match else "N/A"
    
    repos.append({
        'name': repo_path,
        'description': description,
        'stars_today': stars_today,
        'total_stars': total_stars
    })

print(f"{'='*80}")
print(f"GitHub Trending Python Repositories (Daily)")
print(f"{'='*80}")
print()

for i, repo in enumerate(repos, 1):
    print(f"{i}. {repo['name']}")
    print(f"   Description: {repo['description']}")
    print(f"   ⭐ Stars today: {repo['stars_today']} | Total stars: {repo['total_stars']}")
    print()

print(f"{'='*80}")
print(f"Total repos extracted: {len(repos)}")
