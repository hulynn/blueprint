import re
import json

def parse_trending(filepath, language):
    with open(filepath, 'r') as f:
        html = f.read()
    
    # Extract repo hrefs
    repos = re.findall(r'href="(/[^"]+)"[^>]*class="Link"><svg aria-hidden', html)
    
    # Extract descriptions
    descriptions = re.findall(r'<p class="col-9 color-fg-muted my-1 tmp-pr-4">\s*(.*?)\s*</p>', html, re.DOTALL)
    
    # Extract total star counts (after stargazers link)
    stars = re.findall(r'/stargazers".*?>\s*([\d,]+)\s*</a>', html, re.DOTALL)
    
    # Extract stars today
    today_stars = re.findall(r'([\d,]+)\s*stars today', html)
    
    results = []
    for i in range(min(5, len(repos))):
        repo_name = repos[i].strip('/')
        desc = descriptions[i].strip() if i < len(descriptions) else 'No description'
        star = stars[i].strip() if i < len(stars) else 'N/A'
        today = today_stars[i].strip() if i < len(today_stars) else 'N/A'
        results.append({
            "repo": repo_name,
            "description": desc,
            "total_stars": star,
            "stars_today": today
        })
    return results

output = {}
languages = {
    "python": "/sandbox/.hermes/python_trending.html",
    "typescript": "/sandbox/.hermes/typescript_trending.html",
    "rust": "/sandbox/.hermes/rust_trending.html"
}

for lang, filepath in languages.items():
    print(f"\n=== {lang.upper()} TRENDING (Daily) ===")
    trending = parse_trending(filepath, lang)
    output[lang] = trending
    if not trending:
        print("  No results found")
    for i, repo in enumerate(trending, 1):
        print(f"  {i}. {repo['repo']}")
        print(f"     Description: {repo['description'][:120]}")
        print(f"     Stars: {repo['total_stars']} total | {repo['stars_today']} today")
        print()

with open("/sandbox/.hermes/trending_results.json", "w") as f:
    json.dump(output, f, indent=2)

print("\nResults saved to /sandbox/.hermes/trending_results.json")
