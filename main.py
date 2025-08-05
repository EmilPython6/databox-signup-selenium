from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

#OPEN SITE & KEEP OPEN:
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option('detach', True)
driver = webdriver.Chrome(options=chrome_options)
driver.get('https://app.databox.com')

#SIGNUP:
time.sleep(2)
sign_up_link = driver.find_element(By.XPATH, '//*[@id="slide-wrapper"]/div[2]/div/a[2]')
sign_up_link.click()
time.sleep(2)
email_input = driver.find_element(By.XPATH, '//*[@id="form-signup"]/div[1]/div/fieldset/input')
email_input.send_keys('emilpython6+1@gmail.com')
name_input = driver.find_element(By.XPATH, '//*[@id="form-signup"]/div[2]/div/fieldset/input')
name_input.send_keys('Emil Python')
password_input = driver.find_element(By.XPATH, '//*[@id="form-signup"]/div[3]/div/fieldset/input')
password_input.send_keys('pythondataboxsignup6', Keys.ENTER)

#WAIT FOR MANUAL CAPTCHA