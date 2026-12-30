import requests
import time
import undetected_chromedriver as uc
import random
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

# Ініціалізація опцій
options = uc.ChromeOptions()

# 1. Головний прапорець, який приховує автоматизацію
options.add_argument("--disable-blink-features=AutomationControlled")

# 2. Імітація звичайного користувача (повноекранний режим або популярна роздільна здатність)
options.add_argument("--start-maximized")
# Як альтернатива: options.add_argument(f"--window-size={random.randint(1366, 1920)},{random.randint(768, 1080)}")

# 3. Базова мова та локаль (важливо для парсингу локальних даних, як карти)
options.add_argument("--lang=uk-UA,uk,en-US,en")

# 4. Вимкнення зайвих сповіщень та розширень, які можуть видати бота або збити скрипт
options.add_argument("--disable-extensions")
options.add_argument("--disable-popup-blocking")
options.add_argument("--disable-save-password-bubble")
options.add_argument("--disable-notifications")
options.add_argument("--password-store=basic")

# 5. Підміна User-Agent на максимально стандартний (оновлюйте версію Chrome під свою)
options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")

# 6. Створення екземпляра з додатковим захистом на рівні процесів
driver = uc.Chrome(
    options=options,
    use_subprocess=True,
     version_main=150, # Ізолює процес Chrome від процесу Python (дуже важливо для обходу антифрод систем)
)

# 7. Видалення змінної navigator.webdriver на рівні JavaScript (фінальна підчистка)
driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
    "source": """
        Object.defineProperty(navigator, 'webdriver', {
            get: () => undefined
        })
    """
})

# ----- Реєстрація

driver.get("https://flagma.ua/uk/login")
time.sleep(random.uniform(0.5, 3.5))
WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.ID, "LoginForm_username"))).send_keys("makskushniruk52@gmail.com")
WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.ID, "LoginForm_password"))).send_keys("09042010")
WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.ID, 'login_button_main'))).click()
time.sleep(3)
driver.get("https://flagma.ua/uk/index_v2.php?r=company/step0")
time.sleep(3)






driver.quit()