#
# 네이버 메인페이지에서 스포츠 탭을 클릭했을때 보여지는 첫 번째 뉴스기사 스크래핑.
#

from selenium import webdriver
import time


driver = webdriver.Chrome()
driver.get("http://naver.com")


selector = '#newsstand > div.ContentHeaderView-module__content_header___nSgPg > div > ul > li:nth-child(3) > a'
result = driver.find_element("css selector", selector)
result.click()

time.sleep(2) 

selector = '#newsstand > div.MediaView-module__media_area___Z4js3 > div:nth-child(2) > ul > li:nth-child(1) > span > a'
result = driver.find_element("css selector", selector)
print(result.text)



driver.quit()