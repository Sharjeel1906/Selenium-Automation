
from selenium import webdriver
from selenium.webdriver.common.by import By

chrome_option = webdriver.ChromeOptions()
chrome_option.add_experimental_option("detach",True)

driver = webdriver.Chrome(options=chrome_option)
driver.get("https://www.python.org/")

dates = driver.find_elements(By.CSS_SELECTOR,".event-widget time")
names = driver.find_elements(By.CSS_SELECTOR,".event-widget li a")
# price_cents = driver.find_element(By.CLASS_NAME,value="a-price-fraction")

events = {}
for n in range(len(dates)):
    events[n] = {
        "date":dates[n].text,
        "name":names[n].text,
    }
print(events)



driver.quit()