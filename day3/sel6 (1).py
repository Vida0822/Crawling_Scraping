#
# 네이버 메인페이지에서 스포츠 탭을 클릭했을때 보여지는 첫 번째 뉴스기사 스크래핑.
#

from selenium import webdriver
import time


driver = webdriver.Chrome()
driver.get("https://finance.naver.com/")

selector = '#content > div.article > div.section > div.section_sise_top > ul > li:nth-child(4) > a > span'
result = driver.find_element('css selector', selector)
result.click()

time.sleep(3)

selector ="#_topItems4 > tr > th > a"
result = driver.find_elements('css selector', selector)

for item in result:
    print(item.text)


driver.quit()