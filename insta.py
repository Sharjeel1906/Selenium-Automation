from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time



chrome_option = webdriver.ChromeOptions()
chrome_option.add_experimental_option("detach", True)

class InstaFollowers:
    def __init__(self):
        self.driver = webdriver.Chrome(chrome_option)

    def login(self):
        self.driver.get("https://www.instagram.com/")
        time.sleep(5)
        name = self.driver.find_element(By.NAME,"username")
        name.send_keys("")
        passw = self.driver.find_element(By.NAME,"password")
        passw.send_keys("")
        log_in = self.driver.find_element(By.XPATH,'//*[@id="loginForm"]/div/div[3]')
        log_in.click()
        time.sleep(10)
        save_login_prompt = self.driver.find_element(by=By.XPATH, value="//div[contains(text(), 'Not now')]")
        if save_login_prompt:
            save_login_prompt.click()

        time.sleep(7)
        # Click "not now" on notifications prompt
        notifications_prompt = self.driver.find_element(by=By.XPATH, value="// button[contains(text(), 'Not Now')]")
        if notifications_prompt:
            notifications_prompt.click()


    def find_follower(self):
        self.driver.get("https://www.instagram.com/chefsteps/")
        time.sleep(3)
        follower = self.driver.find_element(By.XPATH,"/html/body/div[6]/div[1]/div/div[2]/div/div/div/div/div[2]/div/div/div[2]")
        follower.click()

    def follow(self):
        pass

bot = InstaFollowers()
bot.login()
time.sleep(5)
bot.find_follower()