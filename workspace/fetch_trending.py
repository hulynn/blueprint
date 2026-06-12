import re
import subprocess
import json

def fetch_trending(language):
    url = f"https://github.com/trending/{language}?since=daily"
    result = subprocess.run(["curl", "-s", url], capture_output=True, text=True)
    html = result.stdout
    
    articles = re.findall(r'<article class="Box-row.*?">(.*?)</article>', html, re.DOTALL)
    if not articles:
        articles = re.findall(r'<article class="Box-row">(.*?)</article>', html, re.DOTALL)
    
    repos = []
    for art in articles[:5]:
        name_match = re.search(r'<h2[^>]*>.*?<a[^>]*href="/([^"]+)"', art, re.DOTALL)
        repo_name = name_match.group(1).strip() if name_match else 'unknown'
        
        desc_match = re.search(r'<p class="col-9[^"]*"[^>]*>(.*?)</p>', art, re.DOTALL)
        desc = ''
        if desc_match:
            desc = re.sub(r'<[^>]+>', '', desc_match.group(1)).strip()
        
        stars_match = re.search(r'/stargazers"[^>]*>\s*([\d,]+)\s*</a>', art, re.DOTALL)
        if not stars_match:
            stars_match = re.search(r'stargazers.*?>([\d,]+)</a>', art, re.DOTALL)
        stars = stars_match.group(1).strip() if stars_match else ''
        
        forks_match = re.search(r'/forks"[^>]*>\s*([\d,]+)\s*</a>', art, re.DOTALL)
        if not forks_match:
            forks_match = re.search(r'/members"[^>]*>\s*([\d,]+)\s*</a>', art, re.DOTALL)
        forks = forks_match.group(1).strip() if forks_match else ''
        
        today_match = re.search(r'([\d,]+)\s*stars today', art)
        today = today_match.group(1).strip() if today_match else ''
        
        repos.append({
            "name": repo_name,
            "description": desc,
            "stars": stars,
            "forks": forks,
            "stars_today": today
        })
    
    return repos

results = {}
for lang in ["python", "typescript", "rust"]:
    print(f"Fetching {lang}...")
    results[lang] = fetch_trending(lang)

print("\n" + json.dumps(results, indent=2))
