from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time
url = "https://www.linkedin.com/jobs/search/?currentJobId=4028886876&f_AL=true&keywords=python%20developer&origin=JOB_SEARCH_PAGE_JOB_FILTER&refresh=true"
URL ="https://www.linkedin.com/search/results/all/?keywords=python%20developer&origin=TYPEAHEAD_HISTORY&searchId=dfd6298a-7e08-432b-a19e-0d4824abbeb3&sid=9Or&spellCorrectionEnabled=true"
ACCOUNT_EMAIL = "abc@gmail.com"
ACCOUNT_PASSWORD = ""
phone = ""

# Optional - Keep the browser open (helps diagnose issues if the script crashes)
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get(url=url)

# Click Reject Cookies Button
time.sleep(2)
reject_button = driver.find_element(by=By.XPATH,value='//*[@id="close-small"]')
reject_button.click()

time.sleep(2)

log_button = driver.find_element(by=By.XPATH,value='/html/body/div[1]/header/nav/div/a[2]')
log_button.click()

# Sign in
time.sleep(2)
email_field = driver.find_element(by=By.ID, value="username")
email_field.send_keys(ACCOUNT_EMAIL)
password_field = driver.find_element(by=By.ID, value="password")
password_field.send_keys(ACCOUNT_PASSWORD)
password_field.send_keys(Keys.ENTER)

apply_button = driver.find_element(by=By.XPATH, value='//*[@id="ember193"]')
apply_button.click()

easy_button = driver.find_element(by=By.CSS_SELECTOR, value=".jobs-s-apply button")
easy_button.click()

input = driver.find_element(By.XPATH,'//*[@id="single-line-text-form-component-formElement-urn-li-jobs-'
                                     'applyformcommon-easyApplyFormElement-4009740612-3781560793-phoneNumber-nationalNumber"]')
input.send_keys(phone)