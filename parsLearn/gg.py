from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from bs4 import BeautifulSoup
import time

# headers = {
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
#     "Accept-Language": "uk-UA,uk;q=0.9,en-US;q=0.8" # Кажемо, що ми розуміємо українську та англійську
# }

options = webdriver.ChromeOptions()
    # options.add_argument("--headless") # Розкоментуйте, щоб браузер працював у фоні (без вікна)
options.add_argument("--disable-blink-features=AutomationControlled")

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=options)

driver.get("https://www.scrapethissite.com/pages/forms/")
time.sleep(5)
driver.execute_script("window.scrollBy(0, document.body.scrollHeight);")


choose = driver.find_element(By.CSS_SELECTOR, "select.form-control.col-md-3")
# driver.find_element(By.XPATH, "//option[text()='100']").click()
WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.CSS_SELECTOR, "tr.team")))
buttonNumber = driver.find_elements(By.CSS_SELECTOR, "ul.pagination > li")      #7



numb = 0 
arrayTeams = []
try:
    while numb != buttonNumber:
        WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.CSS_SELECTOR, "tr.team")))
        psge = driver.page_source
        soup = BeautifulSoup(psge, "lxml")
        teams = soup.find_all("td", class_="name")
        for team in teams:
            team_t = team.get_text(strip=True)
            arrayTeams.append(team_t)
        numb += 1
        WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.CSS_SELECTOR, f"ul.pagination li a[href*='page_num={numb}']"))).click()
except:
        # driver.close()
    print("Виникла помилка в циклі while")
finally:
    driver.close()
    print(arrayTeams)







# allP = driver.page_source







driver.close()