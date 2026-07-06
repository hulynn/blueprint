import re
from html import unescape

def parse_trending(filepath, language):
    with open(filepath, 'r', encoding='utf-8') as f:
        html = f.read()
    
    # Find all repo articles
    articles = re.findall(r'<article class="Box-row">(.*?)</article>', html, re.DOTALL)
    
    if not articles:
        articles = re.findall(r'<article[^>]*>(.*?)</article>', html, re.DOTALL)
    
    results = []
    for article in articles[:3]:
        # Extract repo name (owner/repo)
        name_match = re.search(r'<h2[^>]*>.*?<a[^>]*href="(/[^"]+)"[^>]*>', article, re.DOTALL)
        if not name_match:
            name_match = re.search(r'href="(/[^"]+)"', article)
        
        if name_match:
            repo_path = name_match.group(1).strip()
            repo_name = repo_path.lstrip('/')
            url = f"https://github.com{repo_path}"
        else:
            continue
        
        # Extract description
        desc_match = re.search(r'<p[^>]*>(.*?)</p>', article, re.DOTALL)
        description = ""
        if desc_match:
            description = re.sub(r'<[^>]+>', '', desc_match.group(1)).strip()
            description = unescape(description)
        
        # Extract stars - look for stargazers link
        stars_match = re.search(r'href="/[^"]+/stargazers"[^>]*>\s*([\d,]+)\s*</a>', article, re.DOTALL)
        if not stars_match:
            stars_match = re.search(r'stargazers.*?>([\d,]+)</a>', article, re.DOTALL)
        if not stars_match:
            stars_match = re.search(r'octicon-star.*?</svg>\s*([\d,]+)', article, re.DOTALL)
        stars = stars_match.group(1).strip() if stars_match else "N/A"
        
        # Extract forks
        forks_match = re.search(r'href="/[^"]+/forks"[^>]*>\s*([\d,]+)\s*</a>', article, re.DOTALL)
        if not forks_match:
            forks_match = re.search(r'network.*?>([\d,]+)</a>', article, re.DOTALL)
        if not forks_match:
            forks_match = re.search(r'octicon-repo-forked.*?</svg>\s*([\d,]+)', article, re.DOTALL)
        forks = forks_match.group(1).strip() if forks_match else "N/A"
        
        # Extract stars today
        today_match = re.search(r'([\d,]+)\s*stars\s*today', article, re.DOTALL)
        stars_today = today_match.group(1).strip() if today_match else None
        
        results.append({
            'name': repo_name,
            'url': url,
            'description': description,
            'stars': stars,
            'forks': forks,
            'stars_today': stars_today
        })
    
    return results

for lang, filepath in [('Python', '/sandbox/.hermes/trending_python.html'), 
                        ('TypeScript', '/sandbox/.hermes/trending_typescript.html'),
                        ('Rust', '/sandbox/.hermes/trending_rust.html')]:
    print(f"\n{'='*60}")
    print(f"  TRENDING {lang.upper()} REPOSITORIES (Today)")
    print(f"{'='*60}")
    repos = parse_trending(filepath, lang)
    if not repos:
        print("  No repositories found (page may have changed format)")
    for i, repo in enumerate(repos, 1):
        print(f"\n  {i}. {repo['name']}")
        print(f"     URL: {repo['url']}")
        print(f"     Description: {repo['description'] or 'No description'}")
        stars_info = f"     Stars: {repo['stars']} | Forks: {repo['forks']}"
        if repo['stars_today']:
            stars_info += f" | {repo['stars_today']} stars today"
        print(stars_info)
