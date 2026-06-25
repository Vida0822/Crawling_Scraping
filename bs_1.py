from bs4 import BeautifulSoup

html = """
<ul>
<li>
</li>
</ul>
"""

soup = BeautifulSoup(html, "html.parser") 
result = soup.select("ul li")
print(result)