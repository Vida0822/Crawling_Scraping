from bs4 import BeautifulSoup

html = """
<div>	

    <ul> 
        <li>apple</li>
        <li>banana</li>
    </ul>
    <span> grape </span>
</div>
"""

soup = BeautifulSoup(html, 'html.parser')
result = soup.select("div")

print(result[0].text.split()[1])

# print(result[0].string)
# print("-----")
# print(result[0].text)
# print("-----")
# print(result[0].contents)