from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys



chrome_option = webdriver.ChromeOptions()
chrome_option.add_experimental_option("detach", True)



class InternetSpeedTwitterBot:
    def __init__(self):
        self.driver = webdriver.Chrome(chrome_option)
        self.down = 0
        self.up = 0

    def get_speed(self):
        self.driver.get("https://www.speedtest.net/")
        go_button = self.driver.find_element(By.XPATH,'//*[@id="container"]/div[1]/div[3]/div/div/div/div[2]/div[3]/div[1]/a')
        go_button.click()
        sleep(100)
        download = self.driver.find_element(By.XPATH,'//*[@id="container"]/div[1]/div[3]/div/div/div/div[2]/div[3]/div[3]/div/div[3]/div/div/div[2]/div[1]/div[1]/div/div[2]/span')
        downloading_speed = download.text
        self.down = downloading_speed
        print(f"Downloading speed is {downloading_speed}")

        upload = self.driver.find_element(By.XPATH,'//*[@id="container"]/div[1]/div[3]/div/div/div/div[2]/div[3]/div[3]/div/div[3]/div/div/div[2]/div[1]/div[2]/div/div[2]/span')
        uploading_speed  = upload.text
        self.up = uploading_speed
        print(f"Uploading speed is {uploading_speed}")

    def send_message(self):
        self.driver.get("https://www.facebook.com/")
        num = self.driver.find_element(By.NAME,"email")
        num.send_keys("")
        passw = self.driver.find_element(By.NAME,"pass")
        passw.send_keys("")
        log = self.driver.find_element(By.NAME,"login")
        log.send_keys(Keys.ENTER)
        sleep(20)
        msg = self.driver.find_element(By.XPATH,'//*[@id="mount_0_0_Q6"]/div/div/div[1]/div/div[2]/div[5]/div[1]/div[2]/span/span/div/div[1]/svg/g/path')
        msg.click()




bot = InternetSpeedTwitterBot()
bot.send_message()

