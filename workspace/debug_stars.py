import re

with open('/sandbox/.hermes/trending_rust.html', 'r') as f:
    html = f.read()

articles = re.findall(r'<article class="Box-row">(.*?)</article>', html, re.DOTALL)

if articles:
    # Look at the first article's stargazers section
    article = articles[0]
    # Find all instances of "stargazer" context
    star_contexts = re.finditer(r'stargazer', article)
    for m in star_contexts:
        start = max(0, m.start() - 200)
        end = min(len(article), m.end() + 200)
        print("--- CONTEXT ---")
        print(article[start:end])
        print()
