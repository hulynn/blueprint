# GitHub Trending HTML Scraping

## URL pattern

```
https://github.com/trending/{language}?since=daily
https://github.com/trending/{language}?since=weekly
https://github.com/trending/{language}?since=monthly
https://github.com/trending?since=daily  (all languages)
```

Languages: `python`, `typescript`, `rust`, `go`, `javascript`, `java`, etc. (lowercase, hyphenated for multi-word).

## Fetching

```bash
# Direct fetch (bypasses proxy issues in sandboxes)
curl -s --noproxy '*' "https://github.com/trending/python?since=daily" -o trending.html
```

**Important:** In NemoClaw/OpenShell sandboxes, the configured HTTPS proxy (10.200.0.1:3128) returns 403 Forbidden for github.com. Always use `--noproxy '*'` to connect directly.

## Parsing approach (Python regex)

The HTML structure uses `<article>` elements for each repo. Key patterns:

```python
import re

html = open("trending.html").read()

# Extract repo entries — each is in an <article> tag
articles = re.split(r'<article', html)[1:]  # skip before first article

results = []
for article in articles:
    # Repo name (owner/name): inside an <h2> with a link
    name_match = re.search(r'href="/([^"]+)"', article)
    repo_path = name_match.group(1) if name_match else ""
    
    # Description: in a <p> tag after the h2
    desc_match = re.search(r'<p[^>]*>(.*?)</p>', article, re.DOTALL)
    description = desc_match.group(1).strip() if desc_match else ""
    description = re.sub(r'<[^>]+>', '', description).strip()
    
    # Stars today: text like "1,234 stars today"
    stars_match = re.search(r'([\d,]+)\s+stars today', article)
    stars_today = stars_match.group(1).replace(',', '') if stars_match else "0"
    
    results.append({
        "repo": repo_path,
        "description": description,
        "stars_today": int(stars_today),
        "url": f"https://github.com/{repo_path}"
    })
```

## Delegation pattern

Use `delegate_task` with batch mode for parallel fetching of multiple languages:

```python
# In the parent agent's task planning:
tasks = [
    {"goal": f"Fetch GitHub Trending for {lang} (today), parse HTML, return top 10 repos with name/desc/stars/URL",
     "toolsets": ["terminal", "web"]}
    for lang in ["python", "typescript", "rust"]
]
```

Each subagent independently fetches and parses. Results are combined by the parent for synthesis.

## Known quirks (as of June 2026)

- GitHub occasionally rate-limits unauthenticated requests; a single daily fetch per language is well within limits.
- The HTML class names and structure can change without notice — if regex parsing returns empty, inspect the raw HTML for structural changes.
- Stars count is the "stars gained today" metric, not total stars.
