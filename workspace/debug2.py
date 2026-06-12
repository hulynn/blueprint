import re

with open('/sandbox/.hermes/python_trending.html', 'r') as f:
    html = f.read()

articles = re.findall(r'<article class="Box-row.*?">(.*?)</article>', html, re.DOTALL)
if articles:
    first = articles[0]
    # Get the full stargazers link
    star_link = re.search(r'<a[^>]*stargazers[^>]*>.*?</a>', first, re.DOTALL)
    if star_link:
        full_link = star_link.group(0)
        print("FULL STAR LINK:")
        print(full_link)
        print()
        # Extract number after the closing svg tag
        after_svg = re.search(r'</svg>\s*([\d,]+)', full_link)
        if after_svg:
            print(f"Stars: {after_svg.group(1)}")
    
    fork_link = re.search(r'<a[^>]*forks[^>]*>.*?</a>', first, re.DOTALL)
    if fork_link:
        full_link = fork_link.group(0)
        print("\nFULL FORK LINK:")
        print(full_link)
        after_svg = re.search(r'</svg>\s*([\d,]+)', full_link)
        if after_svg:
            print(f"Forks: {after_svg.group(1)}")
