import re

with open('/sandbox/.hermes/trending.html', 'r') as f:
    html = f.read()

articles = re.findall(r'<article class="Box-row">(.*?)</article>', html, re.DOTALL)

# Print rest of first article
if articles:
    print("FIRST ARTICLE (chars 3000-6000):")
    print(articles[0][3000:6000])
