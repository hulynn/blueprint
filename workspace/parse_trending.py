import re
from html import unescape

def parse_trending(filepath, lang):
    with open(filepath, 'r', encoding='utf-8') as f:
        html = f.read()
    
    articles = re.findall(r'<article class="Box-row".*?</article>', html, re.DOTALL)
    
    results = []
    for article in articles[:5]:
        name_match = re.search(r'<h2[^>]*>.*?<a[^>]*href="(/[^"]+)"', article, re.DOTALL)
        if name_match:
            repo_path = name_match.group(1).strip('/')
        else:
            repo_path = "Unknown"
        
        desc_match = re.search(r'<p class="col-9[^"]*"[^>]*>(.*?)</p>', article, re.DOTALL)
        if desc_match:
            description = unescape(desc_match.group(1).strip())
        else:
            description = "No description"
        
        star_match = re.findall(r'<a[^>]*href="[^"]*stargazers[^"]*"[^>]*>\s*([\d,]+)\s*</a>', article, re.DOTALL)
        if not star_match:
            star_match = re.findall(r'class="octicon octicon-star".*?</svg>\s*([\d,]+)', article, re.DOTALL)
        
        total_stars = star_match[0].strip() if star_match else "N/A"
        
        today_match = re.search(r'([\d,]+)\s*stars\s*today', article)
        today_stars = today_match.group(1) if today_match else "N/A"
        
        results.append({
            'repo': repo_path,
            'description': description,
            'total_stars': total_stars,
            'today_stars': today_stars
        })
    
    return results

for lang, filename in [('Python', 'trending_python.html'), ('TypeScript', 'trending_typescript.html'), ('Rust', 'trending_rust.html')]:
    print("")
    print("=" * 60)
    print("  TRENDING " + lang.upper() + " REPOSITORIES (Today)")
    print("=" * 60)
    repos = parse_trending('/sandbox/.hermes/' + filename, lang)
    for i, r in enumerate(repos, 1):
        print("")
        print("  " + str(i) + ". " + r['repo'])
        print("     Stars: " + r['total_stars'] + " total | " + r['today_stars'] + " stars today")
        print("     " + r['description'][:120])
    if not repos:
        print("  No repos found - HTML structure may have changed")
