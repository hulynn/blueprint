import subprocess
import re
import json

def fetch_trending(language):
    url = f"https://github.com/trending/{language}?since=daily"
    result = subprocess.run(["curl", "-s", url], capture_output=True, text=True)
    html = result.stdout
    
    repos = re.findall(r'<h2 class="h3 lh-condensed">.*?<a href="(/[^"]+)"', html, re.DOTALL)
    descriptions = re.findall(r'<p class="col-9 color-fg-muted my-1 pr-4">\s*(.*?)\s*</p>', html, re.DOTALL)
    stars = re.findall(r'stargazers.*?>\s*([\d,]+)\s*</a>', html, re.DOTALL)
    today_stars = re.findall(r'([\d,]+)\s*stars today', html)
    
    results = []
    for i in range(min(5, len(repos))):
        repo_name = repos[i].strip('/')
        desc = descriptions[i].strip() if i < len(descriptions) else 'No description'
        star = stars[i] if i < len(stars) else 'N/A'
        today = today_stars[i] if i < len(today_stars) else 'N/A'
        results.append({
            "repo": repo_name,
            "description": desc,
            "total_stars": star,
            "stars_today": today
        })
    return results

languages = ["python", "typescript", "rust"]
output = {}

for lang in languages:
    print(f"\n=== {lang.upper()} TRENDING ===")
    trending = fetch_trending(lang)
    output[lang] = trending
    for i, repo in enumerate(trending, 1):
        print(f"{i}. {repo['repo']}")
        print(f"   Description: {repo['description']}")
        print(f"   Total Stars: {repo['total_stars']} | Stars today: {repo['stars_today']}")
        print()

with open("/sandbox/.hermes/trending_results.json", "w") as f:
    json.dump(output, f, indent=2)

print("Results saved to /sandbox/.hermes/trending_results.json")
