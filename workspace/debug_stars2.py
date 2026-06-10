import re

with open('/sandbox/.hermes/trending_rust.html', 'r') as f:
    html = f.read()

articles = re.findall(r'<article class="Box-row">(.*?)</article>', html, re.DOTALL)

if articles:
    article = articles[0]
    # Find the stargazers link and grab more context after it
    match = re.search(r'stargazers.*?</a>', article, re.DOTALL)
    if match:
        start = match.start()
        end = min(len(article), match.end() + 50)
        print(article[start:end])
