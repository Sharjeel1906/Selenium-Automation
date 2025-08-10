import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

chrome_option = webdriver.ChromeOptions()
chrome_option.add_experimental_option("detach",True)

driver = webdriver.Chrome(chrome_option)
driver.get("http://orteil.dashnet.org/experiments/cookie/ ")

cookie = driver.find_element(by=By.ID, value="cookie")
timeout = time.time()
while True:
    cookie.click()