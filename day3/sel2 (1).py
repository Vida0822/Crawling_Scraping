from selenium import webdriver


driver = webdriver.Chrome()
driver.get("http://naver.com")


selector = '#newsstand > div.ContentHeaderView-module__content_header___nSgPg > div > ul > li:nth-child(3) > a'
result = driver.find_element("css selector", selector)
result.click()

driver.quit()