#
# 네이버 메인페이지에서 스포츠 탭을 클릭했을때 보여지는 첫 번째 뉴스기사 스크래핑.
#

from selenium import webdriver

driver = webdriver.Chrome()
driver.get("http://naver.com")

selector = '#newsstand > div.ContentHeaderView-module__content_header___nSgPg > div > ul > li:nth-child(3) > a'
result = driver.find_element("css selector", selector)
result.click()

driver.quit()