import re
import json

def parse_trending(filepath, language):
    with open(filepath, 'r', encoding='utf-8') as f:
        html = f.read()
    
    articles = re.findall(r'<article class="Box-row.*?">(.*?)</article>', html, re.DOTALL)
    if not articles:
        articles = re.findall(r'<article[^>]*>(.*?)</article>', html, re.DOTALL)
    
    repos = []
    for art in articles[:5]:
        name_match = re.search(r'<h2[^>]*>.*?<a[^>]*href="/([^"]+)"', art, re.DOTALL)
        if not name_match:
            name_match = re.search(r'href="/([^"]+/[^"]+)"', art, re.DOTALL)
        repo_name = name_match.group(1).strip() if name_match else 'unknown'
        
        desc_match = re.search(r'<p class="col-9[^"]*"[^>]*>(.*?)</p>', art, re.DOTALL)
        desc = ''
        if desc_match:
            desc = re.sub(r'<[^>]+>', '', desc_match.group(1)).strip()
        
        # Find all numbers associated with star/fork svgs or links
        # Total stars - look for the link to /stargazers
        star_link = re.search(r'href="/[^"]+/stargazers"[^>]*>.*?</a>', art, re.DOTALL)
        stars = ''
        if star_link:
            star_num = re.search(r'([\d,]+)', star_link.group(0))
            stars = star_num.group(1).strip() if star_num else ''
        
        # Total forks
        fork_link = re.search(r'href="/[^"]+/forks"[^>]*>.*?</a>', art, re.DOTALL)
        forks = ''
        if fork_link:
            fork_num = re.search(r'([\d,]+)', fork_link.group(0))
            forks = fork_num.group(1).strip() if fork_num else ''
        
        # Stars today
        today_match = re.search(r'([\d,]+)\s*stars today', art)
        today = today_match.group(1).strip() if today_match else ''
        
        repos.append({
            "name": repo_name,
            "description": desc,
            "total_stars": stars,
            "forks": forks,
            "stars_today": today
        })
    
    return repos

results = {}
for lang, filepath in [("python", "/sandbox/.hermes/python_trending.html"), 
                        ("typescript", "/sandbox/.hermes/typescript_trending.html"),
                        ("rust", "/sandbox/.hermes/rust_trending.html")]:
    results[lang] = parse_trending(filepath, lang)

print(json.dumps(results, indent=2))
