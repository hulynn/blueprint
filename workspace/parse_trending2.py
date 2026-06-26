import re

def parse_trending(filepath, language):
    with open(filepath, 'r', encoding='utf-8') as f:
        html = f.read()
    
    repos = re.findall(r'<article class="Box-row">(.*?)</article>', html, re.DOTALL)
    
    print(f"\n{'='*50}")
    print(f"  {language} TRENDING REPOSITORIES (Today)")
    print(f"{'='*50}")
    
    if not repos:
        print("  No repositories found")
        return
    
    count = 0
    for repo in repos[:5]:
        # Extract repo name
        name_match = re.search(r'<h2[^>]*>.*?<a[^>]*href="/([^"]+)"', repo, re.DOTALL)
        name = name_match.group(1).strip() if name_match else 'Unknown'
        
        # Extract description
        desc_match = re.search(r'<p class="col-9[^"]*"[^>]*>(.*?)</p>', repo, re.DOTALL)
        desc = desc_match.group(1).strip() if desc_match else 'No description'
        desc = re.sub(r'<[^>]+>', '', desc).strip()
        desc = re.sub(r'&amp;', '&', desc)
        if not desc:
            desc = 'No description'
        
        # Extract total stars - try multiple patterns
        stars = 'N/A'
        # Pattern: link to stargazers with number
        stars_patterns = [
            r'href="/[^"]+/stargazers"[^>]*>\s*([\d,]+)\s*</a>',
            r'stargazers"[^>]*>.*?>([\d,]+)<',
            r'Link--muted.*?stargazers.*?>\s*([\d,]+)',
            r'octicon-star.*?</svg>\s*([\d,]+)',
        ]
        for pat in stars_patterns:
            m = re.search(pat, repo, re.DOTALL)
            if m:
                stars = m.group(1).strip()
                break
        
        # Extract today's stars
        today_match = re.search(r'([\d,]+)\s*stars today', repo, re.DOTALL)
        today_stars = today_match.group(1).strip() if today_match else 'N/A'
        
        count += 1
        print(f"\n  {count}. {name}")
        print(f"     Description: {desc[:140]}")
        print(f"     ⭐ Total Stars: {stars} | 📈 Today: +{today_stars}")
    
    print()

parse_trending('/sandbox/.hermes/trending_python.html', 'PYTHON')
parse_trending('/sandbox/.hermes/trending_typescript.html', 'TYPESCRIPT')
parse_trending('/sandbox/.hermes/trending_rust.html', 'RUST')
