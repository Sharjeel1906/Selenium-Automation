from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

chrome_option = webdriver.ChromeOptions()
chrome_option.add_experimental_option("detach",True)

driver = webdriver.Chrome(chrome_option)
driver.get("https://secure-retreat-92358.herokuapp.com/")

first_name = driver.find_element(By.NAME,"fName")
first_name.send_keys("Sharjeel",Keys.ENTER)

last_name = driver.find_element(By.NAME,"lName")
last_name.send_keys("Ahmed",Keys.ENTER)

email = driver.find_element(By.NAME,"email")
email.send_keys("sharjeelahmed1906@gmail.com",Keys.ENTER)