from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

chrome_option = webdriver.ChromeOptions()
chrome_option.add_experimental_option("detach",True)

driver = webdriver.Chrome(chrome_option)
driver.get("https://en.wikipedia.org/wiki/Main_Page")

value = driver.find_element(By.CSS_SELECTOR,"#articlecount a")
#value.click()

portals = driver.find_element(By.LINK_TEXT,value="Community portal")
#portals.click()


search = driver.find_element(By.NAME,value="search")
search.send_keys("Python",Keys.ENTER)
