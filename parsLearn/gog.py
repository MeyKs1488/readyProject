from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from bs4 import BeautifulSoup
import requests
import time
import random
import undetected_chromedriver as uc

BOT_TOKEN = "8819100032:AAGmVAfqMg4q_lgUT_2S4_DLHb0EnO_IPBY"
CHANNEL_ID = "@parsMaps"
CHAT_ID = "5133830321"

options = uc.ChromeOptions()
driver = uc.Chrome(options=options)

driver.get("https://www.google.com/maps/search/%D0%B4%D0%B5%D1%82%D0%B5%D0%B9%D0%BB%D1%96%D0%BD%D0%B3+%D1%80%D1%96%D0%B2%D0%BD%D0%B5/@50.6213618,26.1747965,15525m/data=!3m2!1e3!4b1?entry=ttu&g_ep=EgoyMDI2MDkwMi4wIKXMDSoASAFQAw%3D%3D")
time.sleep(random.uniform(2.3, 8.3))
maneDiv = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, "div[role='feed']")))
a = 0
while a != 15:
    driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", maneDiv)
    time.sleep(random.uniform(0.7, 2.5))
    a += 1
time.sleep(random.uniform(5.3, 13.3))
html = maneDiv.get_attribute("innerHTML")
driver.quit()
soup = BeautifulSoup(html, "lxml")
tell = soup.select("div[role='article']")
for t in tell:
    arrayOne = t.get_text(strip=True, separator="&%&")
    myArray = arrayOne.split("&%&")
    for nam in myArray:
        phone = nam.replace(" ", "")
        if phone.isdigit():
            el1 = myArray[2].replace(" ", "")
            el2 = myArray[3].replace(" ", "")
            el3 = myArray[4].replace(" ", "")
            if el1.isalpha():
                url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
                
                data = {
                    "chat_id": CHAT_ID,
                    "text": f"{myArray[2]} | {phone}"
                }
                requests.post(url, data=data)
            if el2.isalpha():
                url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
                
                data = {
                    "chat_id": CHAT_ID,
                    "text": f"{myArray[3]} | {phone}"
                }
                requests.post(url, data=data)
            if el3.isalpha():
                url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
                
                data = {
                    "chat_id": CHAT_ID,
                    "text": f"{myArray[4]} | {phone}"
                }
                requests.post(url, data=data)


