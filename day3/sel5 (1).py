#
# 네이버 메인페이지에서 스포츠 탭을 클릭했을때 보여지는 첫 번째 뉴스기사 스크래핑.
#

from selenium import webdriver
import time


driver = webdriver.Chrome()
driver.get("http://naver.com")


selector = '#query'
result = driver.find_element('css selector', selector)
time.sleep(1)
result.send_keys('Samsung')
time.sleep(3)


driver.quit()