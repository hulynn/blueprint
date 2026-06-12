import re
import json

def parse_trending(filepath, language):
    with open(filepath, 'r', encoding='utf-8') as f:
        html = f.read()
    
    # Try different article patterns
    articles = re.findall(r'<article class="Box-row.*?">(.*?)</article>', html, re.DOTALL)
    if not articles:
        articles = re.findall(r'<article[^>]*>(.*?)</article>', html, re.DOTALL)
    
    if not articles:
        # Try to find the trending section differently
        print(f"  No articles found for {language}. Trying alternative parsing...")
        # Look for repo links pattern
        repo_pattern = re.findall(r'<h2[^>]*class="[^"]*lh-condensed[^"]*"[^>]*>.*?<a[^>]*href="/([^"]+)"[^>]*>', html, re.DOTALL)
        if repo_pattern:
            print(f"  Found {len(repo_pattern)} repos via h2 pattern")
        else:
            # dump a snippet to debug
            print(f"  HTML length: {len(html)}")
            # Find any article-like structure
            idx = html.find('article')
            if idx > -1:
                print(f"  'article' found at position {idx}")
                print(f"  Context: {html[idx-50:idx+200]}")
            else:
                print("  No 'article' tag found at all")
                # Look for trending data
                idx2 = html.find('trending')
                if idx2 > -1:
                    print(f"  'trending' at pos {idx2}: {html[idx2:idx2+300]}")
        return []
    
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
        
        stars_match = re.search(r'/stargazers"[^>]*>\s*([\d,]+)\s*</a>', art, re.DOTALL)
        if not stars_match:
            stars_match = re.search(r'stargazers[^>]*>.*?([\d,]+)', art, re.DOTALL)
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
for lang, filepath in [("python", "/sandbox/.hermes/python_trending.html"), 
                        ("typescript", "/sandbox/.hermes/typescript_trending.html"),
                        ("rust", "/sandbox/.hermes/rust_trending.html")]:
    print(f"Parsing {lang}...")
    results[lang] = parse_trending(filepath, lang)
    print(f"  Found {len(results[lang])} repos")

print("\n" + json.dumps(results, indent=2))
