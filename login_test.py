from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from time import sleep

service = Service("/usr/bin/chromedriver")
driver = webdriver.Chrome(service=service)

driver.get("file:///home/useradm/selenium_project/login.html") 
driver.find_element(By.ID, "username").send_keys("admin")
driver.find_element(By.ID, "password").send_keys("1234")
driver.find_element(By.ID, "loginBtn").click()

sleep(2)

if "Welcome" in driver.page_source:
    print("TEST LOGIN : SUCCESS")
else:
    print("TEST LOGIN : FAILED")

driver.quit()
