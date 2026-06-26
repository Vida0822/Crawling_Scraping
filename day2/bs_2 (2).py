from bs4 import BeautifulSoup

html = """
<ul>
<li class="list-item"> 뉴스 </li>
<li class="list-item"> 증권 </li>
</ul>
"""

soup = BeautifulSoup(html, "html.parser")
result = soup.select("ul > .list-item")

print(result[0].text)