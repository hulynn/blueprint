import subprocess
import re
import json

def fetch_trending(language):
    url = f"https://github.com/trending/{language}?since=daily"
    result = subprocess.run(
        ["curl", "-s", "--noproxy", "*", "-A", "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36", url],
        capture_output=True, text=True
    )
    html = result.stdout
    
    # Split by article tags
    articles = re.split(r'<article class="Box-row">', html)
    if len(articles) <= 1:
        articles = re.split(r'<article class=', html)
    
    repos = []
    for article in articles[1:]:
        # Get repo name from h2 link
        name_match = re.search(r'<h2[^>]*>.*?<a[^>]*href="/([^"]+)"', article, re.DOTALL)
        if not name_match:
            name_match = re.search(r'href="/([^"]+)"', article)
        
        if name_match:
            repo_name = name_match.group(1).strip()
            if '/' in repo_name and not repo_name.startswith('topics/') and repo_name.count('/') == 1:
                # Get description
                desc_match = re.search(r'<p class="col-9[^"]*"[^>]*>(.*?)</p>', article, re.DOTALL)
                desc = ''
                if desc_match:
                    desc = re.sub(r'<[^>]+>', '', desc_match.group(1)).strip()
                
                # Get stars today
                stars_today_match = re.search(r'([\d,]+)\s*stars today', article)
                stars_today = stars_today_match.group(1) if stars_today_match else 'N/A'
                
                repos.append({
                    'name': repo_name,
                    'url': f'https://github.com/{repo_name}',
                    'description': desc,
                    'stars_today': stars_today,
                    'language': language.capitalize()
                })
    
    return repos[:5]

all_repos = []
for lang in ['python', 'typescript', 'rust']:
    repos = fetch_trending(lang)
    all_repos.extend(repos)
    print(f"\n=== {lang.upper()} TRENDING ===")
    for r in repos[:5]:
        print(f"  {r['name']} | {r['stars_today']} stars today")
        print(f"    {r['description'][:150]}")
        print()

# Save JSON
with open('/sandbox/.hermes/trending.json', 'w') as f:
    json.dump(all_repos, f, indent=2)

print(f"\nTotal repos found: {len(all_repos)}")
print("Saved to /sandbox/.hermes/trending.json")
