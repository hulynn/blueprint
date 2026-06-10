import re

with open('/sandbox/.hermes/trending.html', 'r') as f:
    html = f.read()

articles = re.findall(r'<article class="Box-row">(.*?)</article>', html, re.DOTALL)

# Print raw first article to understand structure
if articles:
    print("FIRST ARTICLE RAW (first 3000 chars):")
    print(articles[0][:3000])
