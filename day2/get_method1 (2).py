#
# 연습문제 5)
# 점수의 합계와 평균값을 구하는 코드 작성.
#

from bs4 import BeautifulSoup

html = """
<ul id="score"> 
    <li>50</li>
    <li>60</li>
    <li>40</li>
    <li>100</li>
    <li>95</li>
</ul>
"""

soup = BeautifulSoup(html, 'html.parser')
result = soup.select("#score > li")

sum = 0 #합계

for item in result:
    sum = sum + int(item.string)

print("합계: ",sum)
print("평균: ",sum / len(result))