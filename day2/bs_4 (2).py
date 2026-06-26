from bs4 import BeautifulSoup

html = """
<div>	
    <ul> 
        <li>apple</li>
        <li>banana</li>
        <li> grape </li>
    </ul>
</div>
"""

soup = BeautifulSoup(html, 'html.parser')
result = soup.select_one("li:nth-child(1)")
print(result.string)
result = soup.select_one("li:nth-child(3)")
print(result.string)
