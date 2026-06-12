import re

with open('/sandbox/.hermes/python_trending.html', 'r') as f:
    html = f.read()

articles = re.findall(r'<article class="Box-row.*?">(.*?)</article>', html, re.DOTALL)
if articles:
    # Print first article for inspection
    first = articles[0]
    # Find the stargazers section
    star_section = re.search(r'stargazer.*?(?=<span|</div)', first, re.DOTALL)
    if star_section:
        print("STAR SECTION:", star_section.group(0)[:300])
    
    # Find all links in the first article
    links = re.findall(r'<a[^>]*href="[^"]*"[^>]*>.*?</a>', first, re.DOTALL)
    print("\n\nALL LINKS IN FIRST ARTICLE:")
    for link in links:
        if 'stargazer' in link or 'fork' in link or 'member' in link:
            print(link[:200])
            print()
    
    # Find all numbers
    print("\n\nLOOKING FOR STAR/FORK NUMBERS:")
    # Try finding the specific pattern near the bottom of the article
    bottom = first[-2000:]
    print(bottom[:2000])
