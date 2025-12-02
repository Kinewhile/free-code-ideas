# R"C:\Users\kerols\Downloads\chromedriver\chromedriver\chromedriver.exe"
# "C:/Program Files/BraveSoftware/Brave-Browser/Application/brave.exe"

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from time import sleep
driver=webdriver.Chrome()
driver.get("https://www.google.com")
search_box = driver.find_element(By.NAME,"q")
search_box.send_keys("python")
search_box.send_keys(Keys.ENTER)
sleep(2)

driver.quit()